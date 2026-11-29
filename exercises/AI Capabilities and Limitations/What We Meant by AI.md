# What We Meant by AI

## Q1
### Câu hỏi
```
List five AI-powered features you've interacted with this week. Cast a wide net: autocomplete, photo tagging, spam filtering, chatbot answers, translation, product recommendations, voice assistants.
```

### Câu hỏi (Tiếng Việt)
```
Liệt kê năm tính năng dùng AI mà bạn đã tương tác trong tuần này. Hãy mở rộng phạm vi: tự động hoàn thành văn bản, gắn thẻ ảnh, lọc thư rác, câu trả lời của chatbot, dịch thuật, gợi ý sản phẩm, trợ lý giọng nói.
```

### Trả lời
1. Tạo 1 skill mới theo yêu cầu
2. Mình đưa template code và tạo ra code từ template đó
3. Thảo luận về cơ chế pagination của 1 Function App
4. Chỉnh sửa code để cải thiện kết quả theo 1 metric cho trước.

## Q2
### Câu hỏi
```
For each one, jot down your call: is it producing new content, or is it sorting, ranking, and classifying existing content?
```

### Câu hỏi (Tiếng Việt)
```
Với mỗi tính năng, ghi lại nhận định của bạn: nó đang tạo ra nội dung mới, hay đang sắp xếp, xếp hạng và phân loại nội dung có sẵn?
```

### Trả lời
1. Tạo 1 skill mới theo yêu cầu => tạo ra nội dung mới
2. Mình đưa template code và tạo ra code từ template đó  => phân loại nội dung có sẵn
3. Thảo luận về cơ chế pagination của 1 Function App => tạo ra nội dung mới
4. Chỉnh sửa code để cải thiện kết quả theo 1 metric cho trước. => tạo ra nội dung mới

## Q3
### Câu hỏi
```
Share your list with an AI and ask it to check your calls. For any you got wrong (or weren't sure about), ask it to explain the distinction in one sentence. Then ask: "Which of these five is most likely to have a failure mode this course will help me understand?"
```

### Câu hỏi (Tiếng Việt)
```
Chia sẻ danh sách của bạn với một AI và nhờ nó kiểm tra các nhận định của bạn. Với những mục bạn đoán sai (hoặc không chắc), hãy nhờ nó giải thích sự khác biệt trong một câu. Sau đó hỏi: "Trong năm tính năng này, tính năng nào có nhiều khả năng có kiểu lỗi mà khóa học này sẽ giúp tôi hiểu nhất?"
```

### Trả lời
| # | Tính năng | Nhận định | Lý do |
|---|---|---|---|
| 1 | Tạo skill mới theo yêu cầu | **Tạo mới** | Từ yêu cầu, AI viết ra bộ hướng dẫn chưa tồn tại. Việc sắp xếp yêu cầu thành các mục chỉ là bước phụ. |
| 2 | Tạo code từ template | **Tạo mới (có ràng buộc)** | Template là nội dung có sẵn và quy định cấu trúc, nhưng code đầu ra là mới. |
| 3 | Thảo luận cơ chế pagination của Function App | **Tạo mới là chính, có yếu tố đánh giá** | AI sinh ra lời giải thích và đề xuất. Nếu có so sánh, chọn giữa các phương án thì đó là phần xếp hạng, phục vụ cho nội dung được viết ra. |
| 4 | Chỉnh sửa code để cải thiện một metric | **Kết hợp: tạo mới và chọn lọc theo metric** | AI viết ra phiên bản code mới, còn metric dùng để chấm điểm và quyết định giữ phiên bản nào. Phần xếp hạng có thể do script đánh giá làm, không nhất thiết do AI. |

## Q4
### Câu hỏi
```
Go back to your Lesson 1 task list. For each task, tag it with the property question that feels most relevant right now:
Where do the answers come from? (Next Token Prediction)
What does it know? (Knowledge)
What's it paying attention to? (Working Memory)
How much am I in control? (Steerability)
```

### Câu hỏi (Tiếng Việt)
```
Quay lại danh sách tác vụ ở Bài 1 của bạn. Với mỗi tác vụ, gắn thẻ câu hỏi về thuộc tính mà bạn thấy phù hợp nhất lúc này:
Câu trả lời đến từ đâu? (Next Token Prediction)
Nó biết những gì? (Knowledge)
Nó đang chú ý đến điều gì? (Working Memory)
Tôi kiểm soát được bao nhiêu? (Steerability)
```

### Trả lời
#### Gắn tag cho 4 task

| Task | Tag phù hợp nhất |
|---|---|
| 1. Azure Function App phân trang | **Where do the answers come from?** (Next Token Prediction) |
| 2. Notebook Azure Databricks | **How much am I in control?** (Steerability) |
| 3. Azure Cosmos DB với continuation token | **What does it know?** (Knowledge) |
| 4. Policy Azure API Management | **What does it know?** (Knowledge) |

---

#### Task 1: Azure Function App

**Đề bài:** Viết một Azure Function App bằng Python để nhận `page` và `page_size`, rồi trả về dữ liệu có phân trang.

**Tag:** Where do the answers come from? (Next Token Prediction)

**Giải thích:** Phân trang bằng `page` và `page_size` là mẫu rất phổ biến, nên AI dễ sinh ra code trôi chảy theo khuôn quen thuộc. Rủi ro chính là code trông đúng nhưng bỏ sót trường hợp biên, hoặc tự đoán những gì đề không nói như nguồn dữ liệu.

**Cần kiểm tra:**
- `page <= 0`
- `page_size` quá lớn
- Giá trị không phải số
- Thứ tự sắp xếp ổn định giữa các trang

---

#### Task 2: Azure Databricks

**Đề bài:** Viết notebook PySpark đọc dữ liệu từ bảng Azure Datalake và có thể ghi theo 1 trong 3 cơ chế: overwrite, merge, delete + append.

**Tag:** How much am I in control? (Steerability)

**Giải thích:** Kết quả phụ thuộc nhiều vào việc yêu cầu được mô tả rõ đến đâu. Đề mới nêu tên 3 cơ chế, chưa nói cách chọn cơ chế, khóa merge hay phạm vi dữ liệu bị xóa và ghi đè. Chỉ định sai hoặc thiếu có thể làm mất dữ liệu.

**Cần chỉ định:**
- Định dạng bảng (Delta?)
- Tham số `write_mode`
- Khóa merge
- Điều kiện delete
- Overwrite toàn bảng hay theo partition

**Lưu ý:** Delete + append trên Delta là hai transaction riêng, nên nếu append lỗi thì dữ liệu đã bị xóa. Cân nhắc `replaceWhere` nếu cần atomic.

---

#### Task 3: Azure Cosmos DB

**Đề bài:** Viết một Azure Function App đọc từ Azure Cosmos Database, method GET, có phân trang và dùng cơ chế continuation token, cần giới hạn độ dài continuation token để Function App không bị lỗi.

**Tag:** What does it know? (Knowledge)

**Giải thích:** Giới hạn continuation token là chi tiết hẹp của SDK. AI có thể biết chưa đầy đủ, dùng thông tin cũ, hoặc trộn cú pháp giữa SDK .NET và Python.

**Cần đối chiếu tài liệu:**
- Tham số `continuation_token_limit` (tính bằng KB, không phải số ký tự)
- Mức hỗ trợ continuation token cho truy vấn cross-partition ở phiên bản `azure-cosmos` đang dùng

---

#### Task 4: Azure API Management

**Đề bài:** Viết policy giới hạn 100 lượt gọi mỗi phút theo IP và xác thực `x-api-key` (đã setup trong Azure API Management subscriptions) trước khi chuyển tiếp request tới Function App.

**Tag:** What does it know? (Knowledge)

**Giải thích:** Task đòi hỏi hiểu đúng cơ chế riêng của APIM: cú pháp policy, tier nào hỗ trợ và cách xác thực subscription key. Nếu kiến thức thiếu, AI có thể tự viết đoạn so sánh key thủ công, trong khi APIM tự xác thực được khi API yêu cầu subscription và tên header được đặt là `x-api-key`.

**Cần kiểm tra:**
- Dùng `rate-limit-by-key` với khóa là IP, 100 lượt trong 60 giây
- Tier APIM đang dùng (`rate-limit-by-key` không hỗ trợ Consumption)
- API đã bật "Subscription required"
- Tên header của subscription key là `x-api-key`