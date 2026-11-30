---
name: new-exercise
description: Tạo file bài tập .md trong thư mục exercises/ của một chủ đề (ví dụ "1. AI Capabilities and Limitations/exercises/") từ một title và một bộ câu hỏi/trả lời, theo đúng format của "Intro to AI Capabilities and Limitations.md". Dùng khi người dùng gõ /new-exercise hoặc muốn tạo file exercise mới.
disable-model-invocation: true
---

# new-exercise

Tạo một file bài tập Markdown từ title + bộ câu hỏi/trả lời mà người dùng cung cấp. Người dùng chỉ trả lời **một lượt duy nhất**, nên không hỏi lại từng phần.

## Bước 1 — Hỏi (đúng 1 lượt)

Không đọc file, không gọi tool nào trước. Gửi đúng tin nhắn sau (văn bản thường, không dùng AskUserQuestion), rồi dừng và chờ:

```
Gửi mình toàn bộ trong 1 tin nhắn nhé:

**Title:** <tên bài tập, cũng là tên file>
**Chủ đề:** <tùy chọn — thư mục chủ đề ở gốc repo, ví dụ "AI Capabilities and Limitations">

**Q1**
Câu hỏi: ...
Trả lời: ...

**Q2**
Câu hỏi: ...
Trả lời: ...

(thêm Q3, Q4... tùy ý. Nếu chưa có câu trả lời thì để trống phần "Trả lời".)
```

## Bước 2 — Tạo file

Khi nhận được câu trả lời:

1. **Đường dẫn:** `<Chủ đề>/exercises/<Title>.md`.
   - Nếu người dùng không nêu chủ đề: nếu ở gốc repo chỉ có đúng một thư mục chủ đề (có thư mục con `exercises/`) thì dùng nó; ngược lại hỏi lại đúng phần thiếu. Nêu rõ lựa chọn này ở bước báo cáo.
   - Giữ nguyên dấu cách và chữ hoa trong title/tên chủ đề. Chỉ bỏ các ký tự không hợp lệ trong tên file Windows (`\ / : * ? " < > |`).
   - Nếu file đã tồn tại, **không ghi đè**: hỏi người dùng muốn ghi đè hay đổi tên.
2. **Nội dung:** đúng format dưới đây (xem file mẫu `1. AI Capabilities and Limitations/exercises/Intro to AI Capabilities and Limitations.md`).

````markdown
# <Title>

## Q1
### Câu hỏi
```
<nội dung câu hỏi, giữ nguyên văn>
```

### Câu hỏi (Tiếng Việt)
```
<bản dịch tiếng Việt của câu hỏi>
```

### Trả lời
<nội dung trả lời, giữ nguyên văn và nguyên markdown>

## Q2
### Câu hỏi
```
...
```

### Câu hỏi (Tiếng Việt)
```
...
```

### Trả lời
...
````

Quy tắc:
- Một dòng trống giữa các khối; các mục `## Qn` đánh số liên tục từ 1, không có dòng trống thừa ở cuối file.
- **Câu hỏi** luôn nằm trong code block ba dấu backtick, giữ nguyên ngôn ngữ gốc (thường là tiếng Anh), không sửa.
- **Câu hỏi (Tiếng Việt)** nằm ngay sau câu hỏi gốc, cũng trong code block. Tự dịch sang tiếng Việt, đủ ý, giữ nguyên xuống dòng, danh sách, ký hiệu và nội dung trong dấu ngoặc kép (dịch sang tiếng Việt). Giữ nguyên các thuật ngữ kỹ thuật/tên riêng (ví dụ "Next Token Prediction", tên sản phẩm). Nếu câu hỏi gốc đã là tiếng Việt thì vẫn giữ mục này và chép lại nguyên văn.
- **Trả lời** giữ nguyên văn của người dùng (tiếng Việt, danh sách, heading, code block, đậm/nghiêng...). Không viết lại, không tóm tắt, không thêm ý, không sửa lỗi nội dung. Chỉ được chuẩn hóa khoảng trắng thừa. Nếu câu trả lời chứa code block ba backtick, bao câu hỏi bằng số backtick nhiều hơn khi cần để không vỡ format.
- Nếu một câu không có trả lời, vẫn giữ tiêu đề `### Trả lời` và để trống, không tự điền.
- Nếu title thiếu, hoặc không có câu hỏi nào, hỏi lại đúng phần thiếu đó, không tự bịa.

## Bước 3 — Báo cáo

Trả lời ngắn: đường dẫn file đã tạo và số câu hỏi (kèm số câu chưa có trả lời, nếu có). Không commit trừ khi người dùng yêu cầu.
