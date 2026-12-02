---
name: summarize-lesson
description: Tóm tắt bài giảng của khoá học trên web (Skilljar) từ một link thành file .md trong thư mục chủ đề của repo. Nhận "<url> [tuỳ chọn]", tự xác định khoá, bài và thư mục đích, xem hết văn bản, widget, video, tài liệu, rồi viết và tự kiểm bản tóm tắt. Dùng khi người dùng gõ /summarize-lesson.
disable-model-invocation: true
argument-hint: <url> [--topic] [--lessons] [--depth] [--figures] [--download] [--on-exists] [--dry-run]
---

# summarize-lesson

## Cú pháp

`/summarize-lesson <url> [tuỳ chọn]`

| Tham số | Giá trị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `url` | link một bài học hoặc link trang khoá học | bắt buộc | Nguồn bài giảng |
| `--topic` | số (`2`) hoặc tên thư mục | tự dò theo tên khoá | Thư mục chủ đề để ghi vào |
| `--lessons` | `6`, `6-9`, `next`, `all` | link bài: bài đó; link khoá: `next` | Chọn bài cần làm |
| `--depth` | `short`, `standard`, `detailed` | `standard` | Độ chi tiết |
| `--figures` | `auto`, `none` | `auto` | Có vẽ SVG minh hoạ không |
| `--download` | `ask`, `skip` | `ask` | Tài liệu đính kèm |
| `--on-exists` | `ask`, `skip`, `suffix` | `ask` | Khi file tóm tắt đã có |
| `--dry-run` | cờ | tắt | Chỉ khảo sát và báo sẽ làm gì, không ghi gì |

- Nhận cả `--ten giá-trị` và `--ten=giá-trị`.
- Cú pháp cũ `<số> <url>` vẫn dùng được: số đứng trước link là `--topic`.
- Thiếu `url`, hoặc có tuỳ chọn hay giá trị không có trong bảng: hỏi lại đúng phần đó rồi dừng, không đoán.
- `next` là bài đầu tiên theo thứ tự trên web chưa có file tóm tắt.

Làm Bước 0 và 1 một lần. Sau đó làm Bước 2 đến 7 **tuần tự cho từng bài** (xong bài này mới sang bài sau), rồi Bước 8 một lần. Không dùng subagent: chỉ có một trình duyệt và thứ tự bài cần được giữ.

## Bước 0 — Kiểm tra trình duyệt và đăng nhập

1. Nạp các tool Chrome bằng **một** lệnh ToolSearch: `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__tabs_close_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__find,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__browser_batch`.
2. Gọi `tabs_context_mcp` với `createIfEmpty: true`, mở `url` trong tab của session này. Không dùng lại tab cũ.
3. **Dừng ngay** và báo người dùng nếu:
   - Extension chưa kết nối: nhờ kiểm tra Chrome và extension, trong VS Code gõ `@browser` kèm yêu cầu.
   - Trang đòi đăng nhập: nhờ người dùng đăng nhập trong Chrome. Không tự nhập mật khẩu.

Khi không có trình duyệt, không thay bằng WebFetch (Skilljar trả 403) và không viết tóm tắt theo tên bài. Nếu người dùng chủ động dán nội dung và transcript vào chat thì được viết từ đó, ghi rõ nguồn ở đầu file.

## Bước 1 — Khảo sát khoá học

1. Nếu `url` là một bài học, vẫn lấy danh sách đầy đủ (mục lục bên trái, hoặc quay về trang khoá).
2. Lấy **tên khoá**, **danh sách bài** đúng thứ tự trên web kèm chương, và trạng thái hoàn thành nếu có. Số thứ tự bài đếm từ 1, kể cả quiz.
   - Trên trang khoá học Skilljar, `get_page_text` chỉ trả về đoạn "Data and Privacy" ở cuối trang, **không có danh sách bài**. Lấy mục "Curriculum" bằng `javascript_tool`, rồi đọc từng đoạn `window.__s.slice(0, 950)`, `slice(950, 1900)`... cho đến hết:

     ```js
     {
       const t = document.body.innerText;
       const a = t.indexOf('Curriculum');
       const b = t.indexOf('About this course', a + 'Curriculum'.length + 20);
       window.__s = t.slice(Math.max(a, 0), b > a ? b : undefined).replace(/\n{2,}/g, '\n');
       window.__s.length
     }
     ```

   - Danh sách trộn tên chương với tên bài: chụp màn hình phần Curriculum để phân biệt. Dòng "Course Overview" không phải bài học, không đếm.
3. Xác định thư mục chủ đề ở gốc repo:
   - Có `--topic`: số thì lấy thư mục bắt đầu bằng `<số>. `, tên thì lấy đúng thư mục đó.
   - Không có: tìm thư mục tên `<số>. <Tên khoá>`.
   - Không tìm thấy: tên mới là `<số>. <Tên khoá>`, bỏ ký tự không hợp lệ trên Windows (`\ / : * ? " < > |`). Nếu chưa có số thì đề xuất số lớn nhất hiện có cộng 1 và chờ người dùng đồng ý.
4. Xác định các bài cần làm theo `--lessons`. Số bài không có trong khoá, hoặc `next` không còn bài nào: báo và dừng.

## Bước 2 — Xác định file đích

- Đường dẫn: `<thư mục chủ đề>/summary/<NN>. <Tên bài trên web>.md`, `<NN>` viết 2 chữ số, giữ chữ hoa, bỏ ký tự không hợp lệ.
- So bài đã có theo tên, bỏ tiền tố `NN. `.
- Đã có file thì theo `--on-exists`: `ask` hỏi ghi đè hay đổi tên; `skip` bỏ qua bài; `suffix` ghi thành `<NN>. <Tên bài> (2).md` (tăng số nếu vẫn trùng). Xử lý trước khi xem bài để không làm thừa.

**Nếu có `--dry-run`:** báo tên khoá, danh sách bài (đánh dấu bài đã có tóm tắt), các bài sẽ làm, đường dẫn sẽ ghi, rồi sang bước đóng tab và dừng.

Nếu chưa có, tạo thư mục chủ đề, `summary/` và `documents/` (thư mục trống thì thêm `.gitkeep`). Không đụng đến thư mục khác như `exercises/`.

## Bước 3 — Thu thập toàn bộ nội dung

Xem hết rồi mới viết. Chỉ đọc: **không làm hộ** quiz hay bài tập, không bấm bắt đầu làm quiz, không bấm nút đánh dấu hoàn thành, không gửi feedback.

### 3a. Văn bản

Dùng `get_page_text`, cuộn trang, đi hết các trang con nếu bài có nhiều bước.

### 3b. Nội dung ẩn, video, tài liệu

`get_page_text` **bỏ sót nội dung đang ẩn** (tab, radio, mục thu gọn). Kiểm tra bằng `javascript_tool`:

```js
JSON.stringify({
  frames: [...document.querySelectorAll('iframe')].map(f => f.src.split('?')[0]),
  files: [...document.querySelectorAll('a[href]')].map(a => a.href.split('?')[0])
    .filter(h => /\.(pdf|pptx?|docx?|xlsx?|zip|md)$|download/i.test(h)),
  hidden: {
    details: document.querySelectorAll('details').length,
    radios: document.querySelectorAll('input[type=radio]').length,
    tabs: document.querySelectorAll('[role=tab]').length,
    expanders: document.querySelectorAll('[aria-expanded]').length
  }
})
```

Có nội dung ẩn thì lấy chữ của cả khối widget (kể cả phần đang ẩn), ví dụ với widget dạng radio:

```js
{
  const r = [...document.querySelectorAll('input[type=radio]')];
  let c = r[0].parentElement;
  while (!r.every(x => c.contains(x))) c = c.parentElement;
  const k = c.cloneNode(true);
  k.querySelectorAll('style,script').forEach(n => n.remove());
  const w = document.createTreeWalker(k, NodeFilter.SHOW_TEXT);
  const p = [];
  while (w.nextNode()) { const t = w.currentNode.textContent.trim(); if (t) p.push(t); }
  window.__s = p.join(' | ');
  window.__s.length
}
```

Lưu ý khi dùng `javascript_tool`:
- Kết quả dài bị cắt: lưu vào `window.__s` rồi đọc từng đoạn `window.__s.slice(0, 950)`, `slice(950, 1900)`...
- Bọc code trong `{ }` để không trùng biến giữa các lần chạy.
- Chỉ trả về chữ hiển thị và link đã bỏ query string, không trả về HTML. Nếu kết quả bị chặn thì lấy ít dữ liệu hơn, không tìm cách lách.

### 3c. Video

Với video YouTube nhúng (`youtube.com/embed/<ID>`), mở `https://www.youtube.com/watch?v=<ID>` rồi:

1. Tạm dừng video, mở phần mô tả và transcript:

```js
{
  const v = document.querySelector('video'); v && v.pause();
  const e = document.querySelector('#description-inline-expander #expand, tp-yt-paper-button#expand'); e && e.click();
  await new Promise(r => setTimeout(r, 1500));
  const b = [...document.querySelectorAll('button')].find(b => /transcript|bản chép lời/i.test((b.getAttribute('aria-label') || '') + ' ' + b.textContent));
  b && b.click();
  await new Promise(r => setTimeout(r, 3000));
  window.__s = [...document.querySelectorAll('ytd-transcript-segment-renderer, transcript-segment-view-model')]
    .map(x => x.textContent.replace(/\s+/g, ' ').trim()).join(' ~ ');
  JSON.stringify({ duration: v && v.duration, length: window.__s.length })
}
```

2. Đọc **hết** transcript theo từng đoạn, kiểm tra mốc thời gian cuối khớp độ dài video.
3. Xem phần hình: tắt tiếng, gán `video.currentTime` đến các mốc cách nhau khoảng 30 giây và những chỗ transcript gợi ý có slide hay sơ đồ, rồi chụp màn hình (`scale: 0.5`).

Video ở nơi khác thì tìm phụ đề hoặc transcript trên trình phát. **Không có transcript** thì ghi rõ trong file và báo người dùng, không đoán nội dung. Transcript là nguồn chính: Claude không nghe được âm thanh.

### 3d. Tài liệu đính kèm

Ghi lại tên file, link, dung lượng. Đọc nội dung nếu mở được trên trình duyệt.

## Bước 4 — Kiểm kê độ phủ

Trước khi viết, lập danh sách mọi phần của bài (các heading, từng tab hay mục ẩn, từng video, từng tài liệu) và đánh dấu đã xem hay chưa. Còn phần chưa xem được (bị khoá, thiếu transcript...) thì **báo người dùng và chờ** quyết định có viết tiếp không.

## Bước 5 — Tải tài liệu (chỉ khi có)

- `--download skip`: không tải, ghi tên và link vào mục "Tài liệu đi kèm".
- `--download ask`: hỏi một lần, nêu tên file, nguồn, dung lượng, **chờ đồng ý**. Tải qua trình duyệt rồi chuyển từ Downloads vào `<thư mục chủ đề>/documents/`, giữ tên gốc, không ghi đè khi chưa hỏi.
- Bị từ chối hoặc không tải được thì vẫn tóm tắt và ghi chú rõ.

## Bước 6 — Viết file tóm tắt

Ngôn ngữ: tiếng Việt, giữ nguyên thuật ngữ và tên riêng tiếng Anh. Giọng văn theo mẫu `1. AI Capabilities and Limitations/document/Tom-tat-AI-Capabilities-Limitations.md`. Nếu chủ đề đã có file tóm tắt thì giữ cùng cấu trúc với các file đó.

Theo `--depth`:
- `short`: phần đầu, "Tóm tắt nhanh", ý chính mỗi mục vài gạch đầu dòng, "Thuật ngữ".
- `standard`: đủ cấu trúc bên dưới, có ý then chốt và ví dụ của bài.
- `detailed`: như `standard`, thêm lập luận và mọi ví dụ của từng đoạn. Vẫn diễn đạt lại, không chép nguyên transcript.

```markdown
# <Tên bài học>

> **Nguồn:** <url bài học> · Khoá: <Tên khoá> · Bài <n>/<tổng>
> **Gồm:** <văn bản / widget / video (link, thời lượng, có transcript không) / bài tập / tài liệu>

## Tóm tắt nhanh
## Mục tiêu bài học
## Nội dung chính
<theo đúng trình tự bài: video, widget, key takeaways, bài tập, câu hỏi suy ngẫm, bài tiếp theo>
## Thuật ngữ
## Tài liệu đi kèm
```

Bỏ mục không có nội dung. Chỉ viết những gì có trong bài; phần bổ sung phải ghi "Ghi chú thêm".

Với `--figures auto`, chỉ vẽ khi hình giúp hiểu cấu trúc bài (quy trình, phân loại, so sánh). Lưu SVG ở `summary/hinh-anh/bai<n>-<mo-ta>.svg`, nhúng bằng đường dẫn tương đối, chỉ vẽ những gì bài đã nói.

## Bước 7 — Tự kiểm

Sửa xong mới báo cáo:
- Mọi mục trong danh sách ở Bước 4 đều có trong bản tóm tắt (với `short` là ít nhất ở dạng ý chính).
- Số liệu, tên, câu trích khớp với trang và transcript; không có ý ngoài bài mà chưa đánh dấu.
- Link ảnh trỏ đúng file có thật.

Nếu mục "Trạng thái" trong `.claude/CLAUDE.md` có bài này thì tick xong.

## Bước 8 — Kết thúc

Đóng tab đã mở, trừ khi người dùng muốn giữ. Báo cáo ngắn: file đã tạo, tài liệu đã tải, phần chưa xem được hoặc chưa kiểm tra được, bài đã bỏ qua. Không commit trừ khi người dùng yêu cầu.
