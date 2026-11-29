# Intro to AI Capabilities and Limitations

## Q1
### Câu hỏi
```
List 4–6 tasks you've actually used AI for in the last two weeks. If you haven't used AI much yet, list tasks you'd like to use it for. Be specific: "drafted a client email explaining a project delay" tells you something. "Writing" doesn't.
```

### Trả lời
1. **Azure Function App:** Viết một Azure Function App bằng Python để nhận `page` và `page_size`, rồi trả về dữ liệu có phân trang. 
2. **Azure Databricks:** Viết notebook PySpark đọc dữ liệu từ bảng Azure Datalake và có thể ghi theo 1 trong 3 cơ chế: overwrite, merge, delete + append.
3. **Azure Cosmos DB:** Viết một Azure Function App đọc từ Azure Cosmos Database, method GET, có phân trang và dùng cơ chế continuation token, cần giới hạn độ dài continuation token để Function App không bị lỗi.
4. **Azure API Management:** Viết policy giới hạn 100 lượt gọi mỗi phút theo IP và xác thực x-api-key (đã setup trong Azure API Management subscriptions) trước khi chuyển tiếp request tới Function App.

## Q2
### Câu hỏi
```
For each task, note one line: did the output land on the first try, or did you need to rework it before it was usable? Don't overthink this. A quick gut check is fine.
```

### Trả lời
Các output trên cần tinh chỉnh trước khi có thể đưa vào sử dụng.

## Q3
### Câu hỏi
```
Now share your list with Claude (or any AI assistant) and ask: "For each of these tasks, what's one way this could go wrong if I'm not paying attention?" See if the failure modes it names feel relatable. If they don't, push back: "That doesn't match my experience. Here's what actually went wrong..."
```

### Trả lời
## 1. Function App phân trang: thứ tự không ổn định

- **Rủi ro:** Query không có `ORDER BY`, hoặc sắp xếp theo cột không duy nhất (ví dụ ngày), thì bản ghi có thể bị lặp hoặc mất giữa các trang, trong khi mọi request vẫn trả về 200.
- **Cách tránh:** Sắp xếp kèm một cột duy nhất để phân định, ví dụ `ORDER BY modified_date, id`.
- **Cách kiểm tra:** Duyệt hết các trang khi không có ghi dữ liệu, rồi so số ID không trùng với số bản ghi ở nguồn.

## 2. Databricks: delete + append không atomic

- **Rủi ro:** Với bảng Delta, delete và append là hai commit riêng. Nếu append lỗi thì dữ liệu đã bị xóa. Kể cả khi thành công, người đọc vẫn có thể thấy khoảng trống ở giữa. Batch nguồn rỗng hoặc thiếu làm hậu quả nặng hơn.
- **Cách tránh:** Kiểm tra dữ liệu nguồn trước khi xóa. Nếu đề bài cho phép, dùng một lần overwrite với `replaceWhere`.
- **Nếu bắt buộc làm hai bước:** Ghi lại version của bảng trước khi chạy để có thể restore, và đảm bảo chạy lại vẫn an toàn.

## 3. Cosmos DB: continuation token trong Python chỉ dùng cho một partition

- **Rủi ro:** Python SDK chỉ hỗ trợ continuation token cho query trên một partition. Thiết kế dựa trên query cross-partition có thể lỗi dù đã giới hạn token.
- **Cách tránh:** Truyền `partition_key`, rồi giới hạn kích thước bằng `continuation_token_limit` (đơn vị KB).
- **Lưu ý:** URL encode hoặc Base64 làm token dài hơn, nên hãy test trên HTTP request cuối cùng. Nên truyền token qua header thay vì query string.
- **Nếu API chỉ nhận 3 tham số:** Client vẫn phải gửi token trở lại bằng cách nào đó. Dựng lại trang 380 bằng cách duyệt qua 379 trang trước vẫn sẽ chậm.

## 4. API Management: chỉ kiểm tra có `x-api-key` mà không xác thực

- **Rủi ro:** Policy `check-header` không biết gì về subscription. Nếu không khai báo danh sách giá trị cho phép, chuỗi nào cũng được chấp nhận.
- **Cách tránh:** Bật "Subscription required" và đổi tên header của subscription key trong Settings của API thành `x-api-key`. Gateway sẽ tự xác thực.
- **Policy giới hạn lượt gọi** (đặt trong `<inbound>`):

```xml
<rate-limit-by-key calls="100"
                   renewal-period="60"
                   counter-key="@(context.Request.IpAddress)" />
```

- **Cách kiểm tra:** Gọi bằng key giả (mong đợi 401) và gọi nhanh hơn 100 lần (mong đợi 429, ngưỡng cắt có thể không chính xác tuyệt đối).