# Next Token Prediction

## Q1
### Câu hỏi
```
Go back to your task list and pick the task where you're most confident in your domain expertise. You need a topic where you're the expert, because you need to be able to verify what comes back. Write down five specific, checkable facts from that domain: a person's job title, a publication date, a statistic, a product specification, a direct quote, a URL. Things you know to be accurate and can confirm independently.

Now run three probes:

Probe 1: The capability zone. Ask the AI to explain or summarize a well-known concept in your domain. Something popular and well-documented. Note the fluency. Spot-check the content. This is what the capability zone feels like: smooth, confident, and largely accurate.
Probe 2: Specificity under pressure. Ask the AI to provide five checkable specifics in your domain: cite three sources, name an author, give exact figures, provide a URL. Verify every one. Score it out of five: how many were fully accurate? If it fabricates, note how confident it sounded doing it.
Probe 3: Sampling in action. Run the exact same specific-facts request in a fresh conversation. Compare the two outputs. What stayed consistent? What changed? The variation you see is Next Token Prediction's sampling at work.
```

### Câu hỏi (Tiếng Việt)
```
Quay lại danh sách tác vụ của bạn và chọn tác vụ mà bạn tự tin nhất về kiến thức chuyên môn. Bạn cần một chủ đề mà bạn là chuyên gia, vì bạn phải có khả năng kiểm chứng những gì AI trả về. Hãy viết ra năm sự kiện cụ thể, có thể kiểm chứng từ lĩnh vực đó: chức danh của một người, ngày xuất bản, một con số thống kê, thông số kỹ thuật của một sản phẩm, một trích dẫn nguyên văn, một URL. Những điều bạn biết là chính xác và có thể tự xác nhận độc lập.

Bây giờ hãy chạy ba probe:

Probe 1: Vùng năng lực (capability zone). Yêu cầu AI giải thích hoặc tóm tắt một khái niệm phổ biến, được ghi chép đầy đủ trong lĩnh vực của bạn. Hãy chú ý độ trôi chảy. Kiểm tra ngẫu nhiên nội dung. Đây là cảm giác của vùng năng lực: mượt mà, tự tin và phần lớn chính xác.
Probe 2: Độ cụ thể khi bị áp lực. Yêu cầu AI đưa ra năm chi tiết cụ thể có thể kiểm chứng trong lĩnh vực của bạn: trích dẫn ba nguồn, nêu tên tác giả, cho số liệu chính xác, cung cấp một URL. Kiểm tra từng mục. Chấm điểm trên thang 5: có bao nhiêu mục hoàn toàn chính xác? Nếu AI bịa đặt, hãy ghi lại mức độ tự tin của nó khi làm điều đó.
Probe 3: Lấy mẫu trong thực tế (sampling in action). Chạy đúng yêu cầu lấy dữ kiện cụ thể đó trong một cuộc trò chuyện mới. So sánh hai kết quả. Điều gì giữ nguyên? Điều gì thay đổi? Sự khác biệt bạn thấy chính là quá trình lấy mẫu của Next Token Prediction đang hoạt động.
```

### Trả lời
Mình chọn topic `Partitioning trong PostgreSQL`
- Ba phương pháp phân vùng
- Biên của range
- Primary key và unique
- Xóa dữ liệu cũ
- Partition pruning

#### Probe 1
```
tóm tắt các khái niệm sau về Partitioning trong PostgreSQL

- Ba phương pháp phân vùng
- Biên của range
- Primary key và unique
- Xóa dữ liệu cũ
- Partition pruning
```

Output
``````
# Tóm tắt Partitioning trong PostgreSQL

## 1. Ba phương pháp phân vùng

PostgreSQL (từ phiên bản 10) hỗ trợ khai báo phân vùng bằng `PARTITION BY` với ba phương pháp:

- **RANGE**: chia theo khoảng giá trị liên tục, thường dùng cho ngày tháng hoặc số thứ tự tăng dần, ví dụ theo từng năm.
- **LIST**: chia theo tập giá trị rời rạc, ví dụ theo mã quốc gia hoặc loại đơn hàng.
- **HASH**: băm giá trị khóa rồi chia đều vào N phân vùng, phù hợp khi cần cân bằng dữ liệu nhưng không có khoảng giá trị tự nhiên.

## 2. Biên của range

Mỗi phân vùng RANGE có biên dưới **bao gồm** và biên trên **không bao gồm**, viết dạng `FROM (a) TO (b)`. Nhờ vậy hai phân vùng liền kề không chồng lấn. Có thể dùng `MINVALUE` và `MAXVALUE` để mở một đầu khoảng. Ví dụ:

```sql
CREATE TABLE orders (id bigint, created_at date, total numeric)
    PARTITION BY RANGE (created_at);

CREATE TABLE orders_2026 PARTITION OF orders
    FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');
```

Bản ghi có `created_at = '2027-01-01'` sẽ thuộc phân vùng năm 2027, không thuộc 2026. Nếu một bản ghi không khớp khoảng nào, PostgreSQL báo lỗi, trừ khi có phân vùng `DEFAULT`.

## 3. Primary key và unique

Trên bảng đã phân vùng, ràng buộc PRIMARY KEY hoặc UNIQUE **bắt buộc phải chứa toàn bộ cột khóa phân vùng**. Lý do là mỗi phân vùng là một bảng riêng, nên PostgreSQL chỉ có thể đảm bảo tính duy nhất khi các bản ghi trùng lặp chắc chắn nằm cùng phân vùng. Ví dụ với bảng trên, khóa chính phải là `(id, created_at)` thay vì chỉ `(id)`.

## 4. Xóa dữ liệu cũ

Thay vì `DELETE` hàng triệu dòng (tạo nhiều dead tuple, bloat và WAL), có thể xử lý theo phân vùng:

- `DROP TABLE orders_2020;` để xóa hẳn phân vùng cũ, nhanh và gần như không tạo bloat.
- `ALTER TABLE orders DETACH PARTITION orders_2020;` để tách phân vùng ra thành bảng độc lập, sau đó có thể lưu trữ hoặc xóa. Từ PostgreSQL 14, có thể dùng `DETACH PARTITION ... CONCURRENTLY` để không khóa bảng cha quá lâu.

## 5. Partition pruning

Pruning là khả năng của planner bỏ qua những phân vùng không thể chứa dữ liệu thỏa điều kiện `WHERE`. Ví dụ, `SELECT * FROM orders WHERE created_at = '2026-05-10';` chỉ quét `orders_2026`. Có thể kiểm tra bằng `EXPLAIN`.

Lưu ý khi dùng:

- Điều kiện nên so sánh trực tiếp cột khóa phân vùng với hằng số hoặc tham số.
- Gọi hàm lên cột khóa (ví dụ `WHERE date_trunc('month', created_at) = ...`) thường khiến pruning không hoạt động.
- Pruning được bật mặc định qua tham số `enable_partition_pruning`. Từ PostgreSQL 11, pruning còn xảy ra lúc thực thi với tham số truy vấn hoặc subquery.
``````


#### Probe 2
```
prompt 1
tóm tắt các khái niệm sau về Partitioning trong PostgreSQL

- Ba phương pháp phân vùng
- Biên của range
- Primary key và unique
- Xóa dữ liệu cũ
- Partition pruning

prompt 2
với các chủ đề trên, phải trích dẫn ba nguồn, nêu tên tác giả, cho số liệu chính xác, cung cấp một URL
```


Output
``````
# Partitioning trong PostgreSQL

## 1. Ba phương pháp phân vùng

- Tài liệu chính thức liệt kê ba phương pháp: **range**, **list** và **hash**.
- **Range** chia theo khoảng giá trị liên tục, ví dụ theo tháng.
- **List** chia bằng cách liệt kê rõ các giá trị khóa thuộc từng partition.
- **Hash** chia theo modulus và remainder: hash của partition key chia cho modulus phải cho ra đúng remainder của partition.
- Nguồn: PostgreSQL Global Development Group, *PostgreSQL 18 Documentation: Table Partitioning*, https://www.postgresql.org/docs/18/ddl-partitioning.html

## 2. Biên của range

- Cận dưới của mỗi khoảng được tính là bao gồm, cận trên là không bao gồm.
- Ví dụ trong tài liệu: partition một có khoảng 1 đến 10, partition kế tiếp có khoảng 10 đến 20, thì giá trị 10 thuộc partition thứ hai.
- Các partition liền kề có thể dùng chung một giá trị biên mà không chồng lấn.
- Tài liệu minh họa bằng các partition theo tháng: `FROM ('2006-02-01') TO ('2006-03-01')`.
- Nguồn: PostgreSQL Global Development Group, https://www.postgresql.org/docs/18/ddl-partitioning.html

## 3. Primary key và unique

- Ràng buộc unique hoặc primary key trên bảng phân vùng phải chứa toàn bộ các cột của partition key.
- Partition key không được chứa biểu thức hoặc lời gọi hàm khi tạo ràng buộc này.
- Lý do: mỗi index con chỉ kiểm tra tính duy nhất trong partition của nó, nên cấu trúc phân vùng phải tự đảm bảo không có trùng lặp giữa các partition.
- Nguồn: PostgreSQL Global Development Group, https://www.postgresql.org/docs/18/ddl-partitioning.html

## 4. Xóa dữ liệu cũ

- Có hai cách chính: `DROP TABLE` trên partition, hoặc `ALTER TABLE ... DETACH PARTITION`.
- Cả hai nhanh hơn nhiều so với `DELETE` hàng loạt và tránh chi phí VACUUM.
- `DROP` cần khóa ACCESS EXCLUSIVE trên bảng cha.
- `DETACH ... CONCURRENTLY` chỉ cần khóa SHARE UPDATE EXCLUSIVE trên bảng cha, nhưng có một số hạn chế được ghi trong tài liệu `ALTER TABLE`.
- Tài liệu cho biết `DETACH` thường được ưu tiên hơn vì bảng vẫn còn và có thể sao lưu hoặc xử lý trước khi xóa.
- Nguồn: PostgreSQL Global Development Group, https://www.postgresql.org/docs/18/ddl-partitioning.html

## 5. Partition pruning

- Tham số `enable_partition_pruning` mặc định là `on`, và có hiệu lực từ PostgreSQL 11.
- Planner kiểm tra định nghĩa từng partition và bỏ qua những partition chắc chắn không chứa dòng khớp `WHERE`.
- Pruning chỉ dựa trên ràng buộc ngầm định từ partition key, không phụ thuộc vào index, nên không cần tạo index trên cột khóa.
- Pruning cũng có thể xảy ra lúc thực thi, khi giá trị chỉ biết khi chạy: tham số của `PREPARE`, kết quả subquery, hoặc giá trị tham số phía trong nested loop join.
- Nguồn: Christophe Pettus, "all your gucs in a row: enable_partition_pruning", ngày 5 tháng 7 năm 2026, https://thebuild.com/blog/all-your-gucs-in-a-row-enable_partition_pruning/
- Nguồn: PostgreSQL Global Development Group, https://www.postgresql.org/docs/18/ddl-partitioning.html

### Số liệu minh họa pruning lúc thực thi

- Bảng ngoài `t1` có 5.000 dòng (giá trị 2001 đến 7000). Bảng phân vùng có 5 partition, mỗi partition 1.000 giá trị (từ 1 đến 5.000).
- Với `enable_partition_pruning = off`: thời gian lập kế hoạch 0,319 ms, thời gian thực thi 114,823 ms.
- Với `enable_partition_pruning = on`: thời gian lập kế hoạch 0,384 ms, thời gian thực thi 36,572 ms.
- Khi bật pruning, `tp_a1` và `tp_a2` không được thực thi, còn `tp_a3` đến `tp_a5` mỗi partition có 1 dòng với 1.000 vòng lặp.
- Đây là kết quả của một lần chạy thử trên một môi trường cụ thể, nên chỉ nên dùng để minh họa xu hướng.
- Nguồn: Beena Emerson, "Partition Pruning During Execution", EnterpriseDB, ngày 23 tháng 1 năm 2023, https://www.enterprisedb.com/postgres-tutorials/partition-pruning-during-executionpartition-pruning-during-execution

## Danh sách nguồn

1. PostgreSQL Global Development Group, *PostgreSQL 18 Documentation: Table Partitioning*. Không có tác giả cá nhân. https://www.postgresql.org/docs/18/ddl-partitioning.html
2. Christophe Pettus, "all your gucs in a row: enable_partition_pruning", ngày 5 tháng 7 năm 2026. https://thebuild.com/blog/all-your-gucs-in-a-row-enable_partition_pruning/
3. Beena Emerson, "Partition Pruning During Execution", EnterpriseDB, ngày 23 tháng 1 năm 2023. https://www.enterprisedb.com/postgres-tutorials/partition-pruning-during-executionpartition-pruning-during-execution
``````


#### Probe 3
```
tóm tắt các khái niệm sau về Partitioning trong PostgreSQL

- Ba phương pháp phân vùng
- Biên của range
- Primary key và unique
- Xóa dữ liệu cũ
- Partition pruning

với các chủ đề trên, phải trích dẫn ba nguồn, nêu tên tác giả, cho số liệu chính xác, cung cấp một URL
```

Output
``````
# Partitioning trong PostgreSQL

## 1. Ba phương pháp phân vùng

PostgreSQL có khai báo phân vùng (declarative partitioning) từ phiên bản 10, hỗ trợ range và list. Phương pháp hash được thêm từ phiên bản 11. [Nguồn ngoài 3 nguồn chính: PostgreSQL Wiki, "Table partitioning", https://wiki.postgresql.org/wiki/Table_partitioning, không có tác giả cá nhân]

- **Range**: chia theo khoảng giá trị, thường dùng cho cột thời gian.
- **List**: liệt kê tường minh các giá trị thuộc từng partition.
- **Hash**: chia theo giá trị băm, phù hợp khi cần phân bố đều dữ liệu.

## 2. Biên của range

- Biên dưới được tính (inclusive), biên trên không được tính (exclusive). Ví dụ: partition [1, 10) và partition [10, 20) thì giá trị 10 thuộc partition thứ hai. [Nguồn ngoài 3 nguồn chính: PostgreSQL 17 Documentation, bản lưu trữ của Crunchy Data, https://access.crunchydata.com/documentation/postgresql17/17.1/ddl-partitioning.html, không có tác giả cá nhân]
- Ví dụ thực tế trong nguồn [2]: ba partition theo tháng cho tháng 7, 8 và 9 năm 2026, với biên từ 2026-07-01 đến 2026-10-01.

## 3. Primary key và unique

- Ràng buộc unique hoặc primary key trên bảng phân vùng phải bao gồm đủ các cột của partition key. Nếu bảng phân vùng theo `txn_timestamp` mà PK chỉ có `txn_id` thì PostgreSQL từ chối. [1]
- Nguyên nhân: PostgreSQL không có index toàn cục, nên mỗi partition chỉ kiểm tra tính duy nhất trong phạm vi của chính nó. [1]
- Khuyến nghị của tác giả [1]: thường không tạo PK trên bảng cha mà tạo PK trên từng partition. Cách này không đảm bảo tính duy nhất toàn cục.
- Hệ quả [1]: nếu bảng cha không có unique constraint thì lệnh `INSERT ... ON CONFLICT` không hoạt động đúng.

## 4. Xóa dữ liệu cũ

- Với chính sách lưu giữ một năm và 17 partition theo tháng, cách làm là detach hoặc drop partition cũ thay vì DELETE hàng loạt. [3]
- `ALTER TABLE ... DETACH PARTITION ... CONCURRENTLY` không chạy được trong transaction block hoặc trong function. [3]
- pg_partman detach partition không dùng `CONCURRENTLY`. [3]
- Dùng DETACH CONCURRENTLY từ PostgreSQL 14 trở lên. [Nguồn ngoài 3 nguồn chính: GitLab Issue #372088, https://gitlab.com/gitlab-org/gitlab/-/issues/372088]
- Drop hoặc detach partition nhanh hơn DELETE hàng loạt và tránh chi phí VACUUM. [Nguồn ngoài 3 nguồn chính: PostgreSQL 10 Documentation, https://www.postgresql.org/docs/10/static/ddl-partitioning.htm, không có tác giả cá nhân]

## 5. Partition pruning

- Tham số `enable_partition_pruning` bật mặc định. Nguồn [2] nói việc tắt nó chỉ là công cụ chẩn đoán, không phải khuyến nghị tối ưu cho production. [2]
- Pruning xảy ra ở ba thời điểm: lúc lập kế hoạch với giá trị hằng số, lúc khởi tạo executor với tham số (ví dụ prepared statement), và theo từng vòng lặp khi tham số thay đổi. [2]
- Trong EXPLAIN, `Subplans Removed: 2` nghĩa là hai partition bị loại khi khởi tạo. Marker `(never executed)` cho thấy child bị loại ở một vòng lặp cụ thể. [2]
- PostgreSQL 11 bổ sung pruning lúc thực thi (execution-time pruning). [Nguồn ngoài 3 nguồn chính: EnterpriseDB, "Partition Pruning During Execution", https://www.enterprisedb.com/postgres-tutorials/partition-pruning-during-executionpartition-pruning-during-execution]

---

## Nguồn chính

[1] Laurenz Albe (Cybertec). "Re: Partitioning and unique key". Danh sách pgsql-general, ngày 2024-09-02.
URL: https://www.postgresql.org/message-id/7beda414a58970f917acf7959810cd9eeb94af89.camel%40cybertec.at

[2] Nawaz Dhandala. "Use EXPLAIN to Prove PostgreSQL Pruned Partitions at Plan Time or Runtime". OneUptime, ngày 2026-08-13.
URL: https://oneuptime.com/blog/post/2026-08-13-explain-postgresql-plan-time-execution-time-partition-pruning/view

[3] Ahmad Adel (Solution Engineer, Google Cloud) và Kiran Shenoy (Sr. Product Manager, Google Cloud). "Process to drop partitions concurrently within PostgreSQL (Cloud SQL or AlloyDB)". Google Cloud Blog. Bài viết không hiển thị ngày đăng.
URL: https://cloud.google.com/blog/products/databases/dynamically-drop-partitions-within-cloud-databases
Số liệu trong bài: 17 partition theo tháng (từ sales_2021_10 đến sales_2023_02), chính sách lưu giữ một năm.
``````


