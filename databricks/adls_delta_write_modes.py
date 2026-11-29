# Databricks notebook source
# MAGIC %md
# MAGIC # ADLS Gen2 → Delta table: đọc dữ liệu và ghi bằng overwrite
# MAGIC
# MAGIC Notebook đọc dữ liệu nguồn từ **Azure Data Lake Storage Gen2 (ADLS)** rồi ghi đè (`overwrite`) vào **Delta table** đích.
# MAGIC
# MAGIC Mỗi lần chạy, bảng đích được thay thế hoàn toàn bằng dữ liệu nguồn hiện tại.
# MAGIC Tham số được nhập qua widgets ở đầu notebook. Khi chạy từ Job, truyền tham số tương ứng qua `base_parameters`.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Tham số

# COMMAND ----------

dbutils.widgets.text("source_path", "abfss://raw@<storage_account>.dfs.core.windows.net/sales/", "Source path (ADLS)")
dbutils.widgets.dropdown("source_format", "parquet", ["parquet", "delta", "csv", "json"], "Source format")
dbutils.widgets.text("target_path", "abfss://curated@<storage_account>.dfs.core.windows.net/sales_delta/", "Target Delta path (ADLS)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Xác thực tới ADLS (tùy chọn)
# MAGIC
# MAGIC Nếu workspace đã dùng **Unity Catalog external location** hoặc cluster dùng credential passthrough thì **bỏ qua** cell này.
# MAGIC Nếu dùng Service Principal, lưu client id/secret/tenant id trong Key Vault-backed secret scope và bật `USE_SP_AUTH = True`.

# COMMAND ----------

USE_SP_AUTH = False
STORAGE_ACCOUNT = "<storage_account>"
SECRET_SCOPE = "kv-scope"

if USE_SP_AUTH:
    _host = f"{STORAGE_ACCOUNT}.dfs.core.windows.net"
    _tenant_id = dbutils.secrets.get(SECRET_SCOPE, "sp-tenant-id")
    spark.conf.set(f"fs.azure.account.auth.type.{_host}", "OAuth")
    spark.conf.set(
        f"fs.azure.account.oauth.provider.type.{_host}",
        "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
    )
    spark.conf.set(f"fs.azure.account.oauth2.client.id.{_host}", dbutils.secrets.get(SECRET_SCOPE, "sp-client-id"))
    spark.conf.set(f"fs.azure.account.oauth2.client.secret.{_host}", dbutils.secrets.get(SECRET_SCOPE, "sp-client-secret"))
    spark.conf.set(
        f"fs.azure.account.oauth2.client.endpoint.{_host}",
        f"https://login.microsoftonline.com/{_tenant_id}/oauth2/token",
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Cấu hình và kiểm tra tham số

# COMMAND ----------

from dataclasses import dataclass

from pyspark.sql import DataFrame
from pyspark.sql import functions as F


@dataclass(frozen=True)
class WriteConfig:
    source_path: str
    source_format: str
    target_path: str


def load_config() -> WriteConfig:
    cfg = WriteConfig(
        source_path=dbutils.widgets.get("source_path").strip(),
        source_format=dbutils.widgets.get("source_format").strip(),
        target_path=dbutils.widgets.get("target_path").strip(),
    )

    if cfg.source_path == cfg.target_path:
        raise ValueError("source_path và target_path không được trùng nhau")

    print(f"Config: {cfg}")
    return cfg


cfg = load_config()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Đọc dữ liệu nguồn từ ADLS

# COMMAND ----------

def read_source(cfg: WriteConfig) -> DataFrame:
    reader = spark.read.format(cfg.source_format)
    if cfg.source_format == "csv":
        # Với production nên khai báo schema tường minh thay vì inferSchema.
        reader = reader.option("header", "true").option("inferSchema", "true")
    return reader.load(cfg.source_path)


def check_source(df: DataFrame, cfg: WriteConfig) -> None:
    """Raise sớm nếu nguồn rỗng, để không ghi đè bảng đích bằng dữ liệu rỗng."""
    if df.isEmpty():
        raise ValueError(f"Không có dữ liệu ở nguồn: {cfg.source_path}")


source_df = read_source(cfg)
check_source(source_df, cfg)
print(f"Đọc được {source_df.count()} dòng từ {cfg.source_path}")
display(source_df.limit(20))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Hàm ghi

# COMMAND ----------

def write_overwrite(df: DataFrame, cfg: WriteConfig) -> None:
    (
        df.write.format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")  # cho phép thay đổi schema khi overwrite
        .save(cfg.target_path)
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Ghi vào bảng đích

# COMMAND ----------

print(f"Ghi bằng overwrite -> {cfg.target_path}")
write_overwrite(source_df, cfg)
print("Ghi xong.")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. Kiểm tra kết quả
# MAGIC
# MAGIC Xem lịch sử commit của Delta table. Với mode này, operation phải là `WRITE` với `mode = Overwrite`.

# COMMAND ----------

from delta.tables import DeltaTable

target_df = spark.read.format("delta").load(cfg.target_path)
print(f"Số dòng trong bảng đích: {target_df.count()}")

history = DeltaTable.forPath(spark, cfg.target_path).history(3)
display(history.select("version", "timestamp", "operation", "operationMetrics"))
