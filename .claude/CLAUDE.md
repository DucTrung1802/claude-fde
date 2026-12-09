# Ghi chú dự án: tóm tắt khoá học "AI Fluency for Builders"

Ghi chú này được nạp tự động ở mỗi session mới. Nó mô tả công việc đang làm để không phải giải thích lại.

## Quy ước chung cho mọi khoá học (áp dụng cho cả các chủ đề mới)

- **Thư mục chủ đề ở gốc repo phải đánh số thứ tự**: `<N>. <Tên khoá>`, ví dụ `1. AI Capabilities and Limitations`, `2. AI Fluency for Builders`, `3. Claude Platform - Model Foundations`. Chủ đề mới lấy số lớn nhất hiện có cộng 1. Không tạo thư mục chủ đề không có số.
- **File tóm tắt của từng bài học phải đánh số thứ tự** theo thứ tự trên web: `summary/<NN>. <Tên bài>.md` (2 chữ số). Nếu một khoá chỉ là một gói SCORM duy nhất thì chia file theo từng phần trong mục lục của gói đó và vẫn đánh số liên tục.
- Chủ đề đã làm: 1 (AI Capabilities and Limitations, https://anthropic-partners.skilljar.com/path/claude-fde/ai-capabilities-and-limitations, 14 mục kể cả quiz; đã rà soát lại và viết `summary/01`-`13` có chụp mọi slide video, widget và trang "Try it out" vào `summary/hinh-anh/` (100 ảnh), bỏ Course Quiz bài 14; file cũ `document/Tom-tat-AI-Capabilities-Limitations.md` và `exercises/` giữ nguyên. Widget kéo thả bài 12: cặp Next Token Prediction + Working Memory không hiện thẻ khi kéo nên nội dung lấy từ dữ liệu trong mã widget. Chủ đề này coi như xong), 2 (AI Fluency for Builders, mô tả chi tiết bên dưới), 3 (Claude Platform - Model Foundations, 8 file `01`-`08`, bỏ Quiz; file 07 chủ ý không ghi đáp án; theo yêu cầu riêng của người dùng đã thêm `09. Exercise và Quiz - đáp án gợi ý.md` chỉ đọc không nộp bài, đáp án Quiz lấy từ lời giải thích có sẵn trong DOM của gói SCORM, nội dung nằm trong iframe lồng 2 tầng nên đọc bằng `contentDocument`; ngày 2026-12-09 đã rà soát lại 14 màn hình, bổ sung chi tiết còn thiếu và chèn 54 ảnh chụp các khối thẻ/tab/bảng/callout vào `summary/hinh-anh/` (module không có ảnh hay sơ đồ nhúng). Mẹo: mở thẳng file HTML bên trong (`.../Associate_M1_vF2.html`) ở tab riêng, chuyển màn hình bằng `goTo(i)`, cuộn bằng `#main.scrollTop`, ẩn `footer.footer` rồi chụp bằng `zoom` vùng cột nội dung. Chủ đề này coi như xong), 4 (Choosing the right Claude model, 6 file `01`-`06`, nguồn là chuỗi tutorial trên academy.claude.com chứ không phải Skilljar, bắt đầu từ https://academy.claude.com/tutorials/choosing-a-claude-model-for-work và đi theo mục "Up next": connectors → skills → custom artifacts → Cowork in three steps → Customize Claude; chuỗi khép vòng về bài 05 nên đã dừng. Ngày 2026-12-09 đã rà soát lại cả 6 bài: chụp mọi hình, sơ đồ, hoạt ảnh, widget (đủ 16 trạng thái) và khung hình video YouTube vào `summary/hinh-anh/bai0N-*.png` (81 ảnh), thay SVG vẽ lại bằng ảnh chụp thật. Link https://academy.claude.com/tutorials/choosing-the-right-claude-model tự chuyển về bài 01; mục "Up next" hiện không còn trên trang. Hoạt ảnh trong trang chụp ở trạng thái cuối; tracker mô phỏng ở bài 04 nằm trong iframe sandbox nên chỉ đọc được bằng ảnh. Chủ đề này coi như xong), 5 (Claude Platform 101, 14 bài kể cả quiz, xong bài 01-13 (tên file bỏ dấu `?`), bỏ Quiz bài 14 theo quy ước. Ngày 2026-12-09 đã rà soát lại bài 01-13: chụp mọi hình trong trang (`academy.claude.com/assets/media/*.png`, mở riêng ở tab rồi chụp) và khung hình video YouTube (mở trang watch, chuyển thẻ video ra div fixed toàn màn hình, tua bằng `currentTime`) thành 119 ảnh PNG `summary/hinh-anh/baiNN-*.png` rồi chèn vào từng file; bỏ qua hoặc cắt bớt khung hình lộ API key, token hay email (cảnh `.env` bài 9, màn hình chào Claude Code bài 13). Đã xoá hai SVG tự vẽ `bai1-ba-lop-platform.svg` và `bai12-managed-agent-primitives.svg` vì đã thay bằng ảnh thật; chỉ còn giữ `bai4-agent-loop.svg`. Chủ đề này coi như xong), 6 (Claude Code 101, https://anthropic-partners.skilljar.com/path/claude-fde/claude-code-101, 13 mục kể cả quiz, xong bài 01-12 độ chi tiết `detailed`, bỏ Course quiz bài 13. Lưu ý ID bài không liên tục: Skills là 469848 và Quiz là 469849, luôn lấy thứ tự theo mục lục chứ không theo số ID. Chủ đề này coi như xong), 7 (Claude Code in Action, https://anthropic-partners.skilljar.com/path/claude-fde/claude-code-in-action, 10 mục kể cả quiz, xong bài 01-09 độ chi tiết `detailed` (file 08 đặt tên `Trust It- Verifying Unsupervised Runs.md` vì `:` không hợp lệ trên Windows), bỏ Course Quiz bài 10. Ngày 2026-12-10 đã rà soát lại bài 01-09: chữ trên web đã đủ trong tóm tắt, trang bài không có ảnh nhúng hay tài liệu tải xuống, nên chụp khung hình video YouTube thành 104 ảnh PNG `summary/hinh-anh/baiNN-*.png` và chèn vào từng file; không lấy khung hình lộ chuỗi kết nối, secret (video bài 2) hay email (video bài 4). Mẹo: dựng lưới 16 thumbnail (mỗi 2,5-3 giây) trên canvas phủ trang watch để chọn khung, rồi vẽ khung đã chọn lên canvas và chụp bằng `zoom`. Chủ đề này coi như xong), 8 (Introduction to Model Context Protocol, https://anthropic-partners.skilljar.com/path/claude-fde/introduction-to-model-context-protocol, 14 mục kể cả quiz và survey, xong bài 01-06, 08-12 và 14 độ chi tiết `detailed`; bỏ bài 07 Course satisfaction survey và bài 13 Final assessment on MCP, nên không có file 07 và 13. Video là JW Player, lấy transcript từ track phụ đề tiếng Anh qua `jwplayer().getPlaylist()`. Bài 04 có hai file zip `cli_project.zip` và `cli_project_COMPLETE.zip` chưa tải, chờ người dùng đồng ý), 9 (Introduction to agent skills, https://anthropic-partners.skilljar.com/path/claude-fde/introduction-to-agent-skills, 6 bài không có quiz, xong bài 01-06 độ chi tiết `detailed`, video YouTube; video bài 01 trùng với bài Skills ở chủ đề 6. Ngày 2026-12-10 đã rà soát lại bài 01-06: chụp đủ 12 ảnh trong trang và 71 khung hình video thành 83 ảnh PNG `summary/hinh-anh/baiNN-*.png`; phụ đề tự động đôi khi nghe nhầm (docs thành dogs) nên đối chiếu với hình. Mẹo chọn khung hình video: lấy mẫu mỗi 2 giây vào canvas, lọc cảnh đổi rồi dựng lưới thumbnail ngay trên trang để xem một lượt. Chủ đề này coi như xong), 10 (Delivery Methodology, https://anthropic-partners.skilljar.com/path/claude-fde/delivery-methodology, 7 bài không có quiz, xong bài 01-07 độ chi tiết `detailed`; trang HTML tương tác không có video, mỗi bài có simulation "Make the call" hoặc bài tập, nội dung ẩn lấy từ DOM bằng `document.body.cloneNode` + TreeWalker, không bấm chơi. Tiêu đề cuối bài đôi khi khác mục lục (ví dụ bài 3 ghi "Baseline capture and ROI measurement", bài 4 ghi "The adoption curve"), luôn lấy tên theo tiêu đề thật của trang. Chủ đề này coi như xong).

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

Dùng skill `/summarize-lesson <url> [tuỳ chọn]` (xem `.claude/skills/summarize-lesson/SKILL.md`), ví dụ `/summarize-lesson https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders/ --lessons next`. Link bài học thì làm đúng bài đó, link khoá học thì làm bài tiếp theo chưa có tóm tắt. Thêm `--dry-run` để xem trước sẽ làm gì.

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
- [x] Bài 6 "Discernment for code" → `summary/06. Discernment for code.md`.
- [x] Bài 7 "Discernment for user experience" → `summary/07. Discernment for user experience.md`.
- [x] Bài 8 "Stand behind what you build" → `summary/08. Stand behind what you build.md`.
- [x] Bài 9 "Closure & looking forward" → `summary/09. Closure & looking forward.md`.
- Bài 10 "Course quiz": không tạo file tóm tắt (đã quyết định bỏ). Chủ đề này coi như xong.
- Ngày 2026-12-09 đã rà soát lại bài 01-09: chụp mọi slide video YouTube và trạng thái widget (`sb-*`: roadmap, toolkit, lens, UX Lab) thành 139 ảnh PNG `summary/hinh-anh/baiNN-*.png` rồi chèn vào từng file; các SVG cũ giữ lại, ghi chú là "sơ đồ tự vẽ". Bổ sung nội dung còn thiếu (số liệu biểu đồ bài 2, demo Woolf bài 3, demo Hearth bài 8...). Mẹo: Skilljar bị Dark Reader đổi màu, chặn bằng `<meta name="darkreader-lock">`; widget đổi trạng thái bằng `input.click()` qua JS.

Cập nhật danh sách này sau mỗi bài hoàn thành.
