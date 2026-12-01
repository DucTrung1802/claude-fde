# Ghi chú dự án: tóm tắt khoá học "AI Fluency for Builders"

Ghi chú này được nạp tự động ở mỗi session mới. Nó mô tả công việc đang làm để không phải giải thích lại.

## Mục tiêu

Xem toàn bộ nội dung khoá học **AI Fluency for Builders** trên web, rồi tóm tắt từng bài học nhỏ thành file Markdown trong repo.

- URL khoá học: https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders/
- Thư mục local tương ứng: `2. AI Fluency for Builders/`
- Trang web có 10 bài học, chia theo các nhóm: Introduction and AI Fluency framework, How AI works, The 4D framework for builders, Discernment for builders, Tying it all together, Wrapping up. Tên từng bài học cần xác nhận lại trên web khi bắt đầu.

## Cấu trúc thư mục

```
2. AI Fluency for Builders/
├── summary/      # mỗi bài học nhỏ = 1 file .md tóm tắt
└── documents/    # tài liệu tải xuống từ web (PDF, slide...), nếu có
```

## Cách chạy

Dùng skill `/summarize-lesson <số thứ tự> <url>` (xem `.claude/skills/summarize-lesson/SKILL.md`), ví dụ `/summarize-lesson 2 https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders/`. Skill sẽ khảo sát web, hỏi chọn bài, tạo thư mục rồi ghi file tóm tắt.

## Quy tắc làm việc

1. **Mỗi bài học nhỏ có đúng một file tóm tắt** trong `summary/`. Tên file là `<NN>. <tên bài học trên web>.md`, với `<NN>` là số thứ tự bài (2 chữ số), ví dụ bài đầu tiên là `summary/01. Welcome to AI Fluency for builders.md`. Hình minh họa SVG để ở `summary/hinh-anh/`.
2. **Xem hết toàn bộ nội dung của bài trước khi tóm tắt**: văn bản, chỉ dẫn, video, tài liệu đính kèm. Không tóm tắt khi mới xem một phần.
3. **Tài liệu tải xuống**: nếu bài có tài liệu cho tải xuống, lưu vào `documents/`. Trước khi tải phải hỏi người dùng (nêu tên file, nguồn, dung lượng).
4. **Làm tuần tự theo thứ tự bài học trên web**. Bài đầu tiên là "Welcome to AI Fluency for builders".
5. **Không ghi đè** file tóm tắt đã có mà chưa hỏi người dùng.

## Tham khảo định dạng

Chủ đề trước đã làm xong ở `1. AI Capabilities and Limitations/`. Dùng bản tóm tắt `document/Tom-tat-AI-Capabilities-Limitations.md` ở đó làm mẫu về giọng văn và độ chi tiết: viết bằng tiếng Việt, giữ nguyên thuật ngữ tiếng Anh.

## Trạng thái

- [x] Tạo thư mục `summary/` và `documents/` (mỗi thư mục có `.gitkeep` để git giữ lại khi còn trống).
- [x] Bài 1 "Welcome to AI Fluency for builders" → `summary/01. Welcome to AI Fluency for builders.md`.
- [x] Bài 2 "The 4D Framework" → `summary/02. The 4D Framework.md`.
- [x] Bài 3 "AI capabilities & limitations" → `summary/03. AI capabilities & limitations.md`.
- [x] Bài 4 "Delegation & the builder's toolkit" → `summary/04. Delegation & the builder's toolkit.md`.
- [x] Bài 5 "Description & building great things" → `summary/05. Description & building great things.md`.
- [ ] Bài 6-10: Discernment for code, Discernment for user experience, Stand behind what you build, Closure & looking forward, Course quiz.

Cập nhật danh sách này sau mỗi bài hoàn thành.
