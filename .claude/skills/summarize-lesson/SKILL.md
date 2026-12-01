---
name: summarize-lesson
description: Tóm tắt một bài học nhỏ của khoá học trên web (Skilljar) thành file .md trong thư mục chủ đề của repo. Nhận tham số "<số thứ tự> <url>", khảo sát danh sách bài học trên web, hỏi người dùng chọn bài, rồi tạo thư mục chủ đề + summary/ + documents/ và ghi file tóm tắt. Dùng khi người dùng gõ /summarize-lesson.
disable-model-invocation: true
argument-hint: <số thứ tự> <url>
---

# summarize-lesson

Cú pháp: `/summarize-lesson <số thứ tự> <url>`

- `<số thứ tự>`: số đứng đầu tên thư mục chủ đề, ví dụ `2` cho `2. AI Fluency for Builders`.
- `<url>`: trang khoá học trên web (trang liệt kê các bài học), hoặc trang một bài học bất kỳ trong khoá đó.

Thiếu một trong hai tham số thì hỏi lại đúng phần thiếu rồi dừng.

## Bước 1 — Khảo sát trên web (chưa ghi gì vào repo)

1. Nạp các tool Chrome bằng **một** lệnh ToolSearch duy nhất: `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__find,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__tabs_close_mcp`.
2. Gọi `tabs_context_mcp` với `createIfEmpty: true`, mở `<url>` trong tab của session này. Không dùng lại tab cũ.
3. Nếu `<url>` là một bài học chứ không phải trang khoá học, theo link quay về khoá học (ví dụ "Back to ...") để lấy danh sách đầy đủ.
4. Đọc trang và lấy:
   - **Tiêu đề lớn** của khoá học (thường là heading chính, ví dụ "AI Fluency for Builders").
   - **Danh sách bài học nhỏ** theo đúng thứ tự trên web, kèm nhóm/chương chứa chúng.
   - Trạng thái hoàn thành từng bài, nếu trang có hiển thị.
5. Nếu trang yêu cầu đăng nhập, dừng lại và nhờ người dùng đăng nhập trong Chrome. Không tự nhập mật khẩu.
6. Xác định thư mục chủ đề: tìm ở gốc repo thư mục có tên bắt đầu bằng `<số thứ tự>. `.
   - Nếu có, dùng thư mục đó và xem `summary/` để biết bài nào đã có file tóm tắt (so khớp theo tên bài, bỏ tiền tố số thứ tự `NN. ` ở đầu tên file).
   - Nếu chưa có, tên sẽ là `<số thứ tự>. <Tiêu đề lớn>`. Chưa tạo ở bước này.

## Bước 2 — Hỏi người dùng chọn bài

Gửi danh sách dạng văn bản thường (không dùng AskUserQuestion vì giới hạn 4 lựa chọn), một dòng mỗi bài, đánh dấu bài đã có file tóm tắt:

```
Khoá: <Tiêu đề lớn>  →  thư mục: <tên thư mục sẽ dùng> (<đã có | sẽ tạo mới>)

1. <Bài 1>  ✅ đã có tóm tắt
2. <Bài 2>
3. <Bài 3>
...

Bạn muốn tóm tắt bài nào? (trả lời số hoặc tên bài)
```

Rồi dừng và chờ. Chấp nhận trả lời một hoặc nhiều bài; làm lần lượt từng bài từ Bước 3 trở đi.

## Bước 3 — Tạo thư mục

Chỉ làm sau khi người dùng đã chọn bài:

1. Tạo thư mục chủ đề `<số thứ tự>. <Tiêu đề lớn>` nếu chưa có. Giữ nguyên dấu cách và chữ hoa của tiêu đề, chỉ bỏ ký tự không hợp lệ trong tên file Windows (`\ / : * ? " < > |`).
2. Trong đó tạo `summary/` và `documents/` nếu chưa có. Thư mục nào còn trống thì thêm file `.gitkeep` để git giữ lại.

Không đụng đến các thư mục khác của chủ đề (ví dụ `exercises/`).

## Bước 4 — Xem toàn bộ bài học

Mở bài đã chọn và xem hết, không tóm tắt khi mới xem một phần:

- **Văn bản và chỉ dẫn:** dùng `get_page_text` / `read_page`; cuộn hoặc bấm các mục thu gọn nếu cần. Bài có nhiều trang/bước con thì đi hết.
- **Video:** không xem được hình, nên lấy **transcript/phụ đề** nếu trang có. Không có transcript thì ghi rõ trong file tóm tắt và báo người dùng, không bịa nội dung video.
- **Tài liệu đính kèm (PDF, slide...):** liệt kê tên file, link và dung lượng nếu thấy. Đọc nội dung nếu mở được trên trình duyệt.
- **Không làm hộ** bài kiểm tra, quiz hay bài tập có chấm điểm trên web. Chỉ ghi lại nội dung và mô tả chúng.

## Bước 5 — Tải tài liệu (chỉ khi có)

Nếu bài có file cho tải xuống (PDF...):

1. Hỏi người dùng một lần, nêu tên file, nguồn và dung lượng. Chờ xác nhận mới tải.
2. Sau khi xác nhận, tải qua trình duyệt, rồi chuyển file từ thư mục Downloads vào `<thư mục chủ đề>/documents/`. Giữ nguyên tên file gốc. Không ghi đè file đã có mà chưa hỏi.
3. Nếu người dùng từ chối hoặc không tải được, vẫn tóm tắt dựa trên nội dung xem được và ghi chú rõ.

## Bước 6 — Viết file tóm tắt

Đường dẫn: `<thư mục chủ đề>/summary/<NN>. <Tên bài học>.md`, trong đó `<NN>` là số thứ tự bài trên web (kể cả bài quiz), viết 2 chữ số (`01`, `02`... `10`) để thư mục xếp đúng thứ tự. Tên bài đúng như trên web (giữ chữ hoa, bỏ ký tự không hợp lệ). Ví dụ: `01. Welcome to AI Fluency for builders.md`. Nếu file đã tồn tại thì **không ghi đè**, hỏi người dùng ghi đè hay đổi tên.

Hình minh họa (nếu có) lưu ở `<thư mục chủ đề>/summary/hinh-anh/` dưới dạng SVG, đặt tên `bai<n>-<mo-ta>.svg`, nhúng vào file tóm tắt bằng đường dẫn tương đối `hinh-anh/...`. Chỉ vẽ những gì bài đã nói, không thêm ý ngoài.

Ngôn ngữ: tiếng Việt, giữ nguyên thuật ngữ và tên riêng tiếng Anh. Giọng văn và độ chi tiết theo mẫu `1. AI Capabilities and Limitations/document/Tom-tat-AI-Capabilities-Limitations.md`.

Cấu trúc gợi ý (bỏ mục nào không có nội dung):

```markdown
# <Tên bài học>

> **Nguồn:** <url bài học> · Khoá: <Tiêu đề lớn> · Bài <n>/<tổng>
> **Gồm:** <văn bản / video (có hay không có transcript) / tài liệu đính kèm>

## Tóm tắt nhanh
<3-5 gạch đầu dòng>

## Nội dung chính
<các mục theo đúng trình tự bài học; ý then chốt in đậm>

## Thuật ngữ
<thuật ngữ: giải thích ngắn>

## Tài liệu đi kèm
<tên file trong documents/ nếu có, hoặc "Không có">
```

Chỉ viết những gì có trong bài. Không thêm kiến thức ngoài; nếu phải bổ sung thì ghi rõ là ghi chú thêm.

## Bước 7 — Báo cáo

Trả lời ngắn: đường dẫn file tóm tắt, file nào đã tải vào `documents/`, và những gì chưa xem được (video không có transcript, phần bị khoá...). Nếu mục "Trạng thái" trong `.claude/CLAUDE.md` có bài này thì tick xong. Không commit trừ khi người dùng yêu cầu. Đóng tab đã mở khi xong, trừ khi người dùng muốn giữ.
