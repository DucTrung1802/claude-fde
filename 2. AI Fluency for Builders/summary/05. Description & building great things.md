# Description & building great things

> **Nguồn:** https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders/486160 · Khoá: AI Fluency for Builders · Bài 5/10
> **Gồm:** văn bản + video "Describing what users need" (trang ghi 5 phút, video thực tế 5:12, có transcript đầy đủ trên YouTube) + bài tập "The Clinic Wait Time Project, Part 2" (5 bước, lần đầu trong khoá có build thật). Thời lượng ước tính của bài: 45 phút. Không có widget tương tác hay tài liệu tải xuống.

## Tóm tắt nhanh

- Đa số khoá AI training coi **Description** là prompt engineering. Bài này mở rộng nó thành **Description Chain**: **user voice → product requirement → technical spec → AI instruction**. Prompt engineering chỉ là một mắt xích.
- **Builder là người "phiên dịch" ở mọi bước.** AI không nghe được điều người dùng không nói ra.
- **"Code chạy được nhưng sản phẩm thì không" là một Description failure**, không phải bug. Phải lần ngược lên mắt xích nào đã gãy ở phía trên.
- **Test là dạng Description chính xác nhất**: nó không thể bị hiểu sai vì chỉ có pass hoặc fail. Nếu test pass mà người dùng vẫn không hài lòng, nghĩa là bạn đã mô tả sai ý định.
- Mỗi bước đều có các quyết định phán đoán mà bước trước không đưa ra hộ bạn.
- Bài tập Part 2: viết requirement, spec, siết acceptance tests, viết prompt, **build bản đầu tiên** rồi demo cho một người đóng vai bệnh nhân.

## Mục tiêu bài học

Sau bài này bạn có thể:

- Chuyển một nhu cầu của người dùng thành chỉ dẫn chính xác cho AI bằng **Description Chain**.
- Nhận ra khi một Description failure lan xuống các bước sau và lần ngược về mắt xích bị gãy.
- Diễn đạt ý định bằng test, để AI biết chính xác thành công trông như thế nào.

## Nội dung chính

### 1. Video "Describing what users need"

**Bối cảnh.** Ở module trước, bạn đã dành thời gian hiểu vấn đề trước khi chạm vào công cụ: viết problem brief, viết acceptance tests, quyết định giữ gì và delegate gì cho AI. Giờ phải biến tất cả thành thứ AI thực sự hành động được.

**Cách tiếp cận khác.** Đa số khoá AI training coi Description là prompt engineering. Ở đây ta xét mọi khía cạnh của Description giúp giải quyết vấn đề đã xác định rõ. Description là một **năng lực cấp cao, vẫn còn giá trị lâu hơn các mẹo và thủ thuật có thể thay đổi từ model này sang model khác**.

**Description Chain** gồm 4 bước gắn trực tiếp với các capability trong toolkit (Empathy → Design → Architecture → Implementation), với builder là người phiên dịch và là trung tâm của mỗi bước. Ví dụ lấy từ chính dự án phòng khám:

| Bước | Là gì | Ví dụ trong video | Ghi chú quan trọng |
|---|---|---|---|
| **1. User voice** | Điều một người thật sự nói. | *"I want to see wait times before I go to the clinic."* | Giọng điệu và cảm xúc mang theo ngữ cảnh mà người nói không nói ra: đã chờ hai tiếng, có đứa trẻ trong xe, đang chọn giữa phòng khám này và urgent care bên kia thành phố. Dùng empathy của bạn để thấy điều không được nói ra. Đây mới là **nguyên liệu thô**: đúng, nhưng chưa build được. |
| **2. Product requirement** | Thu hẹp nhu cầu thô thành thứ đo được. | *"Patients can view estimated wait times via a mobile-friendly webpage, perhaps updated every five minutes."* | Bạn đã đưa ra các quyết định: **mobile-friendly, không phải app; estimated, không phải exact; mỗi 5 phút, không phải real time.** Mỗi cái là một phán đoán dựa trên empathy work của bạn. Tiêu chí rõ ràng, cụ thể giúp AI làm việc tốt hơn ở bước implementation. |
| **3. Technical spec** | Bắt đầu vào việc build thật. | *"A web app that pulls a clinic API for wait data and displays it with a responsive UI, refreshing on a five minute interval."* | Triển khai được: kỹ sư hay AI đều đọc rồi bắt đầu build được. Nhưng vẫn còn chỗ trống: dùng stack nào? Xử lý lỗi ra sao? Chuyện gì xảy ra khi hệ thống ngừng? |
| **4. AI instruction** | Chỉ dẫn cụ thể, có ngữ cảnh, có ràng buộc, có edge case rõ ràng. | Stack bạn dùng, hình dạng dữ liệu, việc phải làm khi không có dữ liệu, và test mà nó phải pass. | Điều then chốt: đưa cho AI những thứ cụ thể nó **có thể tự kiểm chứng**. Việc này giúp nó làm việc hiệu quả hơn và lâu hơn. |

![Description Chain](hinh-anh/bai5-description-chain.svg)

**Vì sao điều này quan trọng.** Builder nghĩ kỹ để mô tả cẩn thận mọi khía cạnh của vấn đề sẽ có kết quả tốt nhất từ AI. **Mô tả càng chu đáo, output càng tốt.** Những điều AI không làm được thay bạn:

- **AI không nghe được điều người dùng không nói.**
- Nó không thể quyết định rằng "estimated" là requirement đúng vì thời gian chính xác sẽ khiến nhân viên phòng khám lo bị ràng buộc phải đúng.
- Nó không thể biết rằng tính responsive quan trọng vì bệnh nhân kiểm tra thời gian chờ khi đang trên đường.
- Bạn biết những điều đó. Việc của bạn là **mang chúng nguyên vẹn** khi mô tả điều bạn cần cho AI.

**Khi bản dịch bị gãy.** Có một kiểu thất bại đặc trưng: **code chạy được nhưng sản phẩm thì không**. Test có thể pass nhưng người dùng vẫn bực bội. Đó **không phải bug mà là Description failure**, và thường nằm **ở phía trên prompt**. Vì vậy một phần lớn công việc của builder mang tính **điều tra pháp y (forensic)**: khi thứ bạn build trượt mục tiêu, hãy lần ngược về:

1. **User understanding failure:** bạn chưa từng thực sự nghe được điều họ cần ngay từ đầu.
2. **Requirement failure:** bạn nghe đúng nhưng định phạm vi sai.
3. **Spec failure:** requirement đúng nhưng bản dịch kỹ thuật làm mất đi điều gì đó.
4. **Prompt failure:** mọi thứ phía trên đều vững, bạn chỉ chỉ dẫn AI kém.

![Lần ngược Description Chain khi sản phẩm trượt mục tiêu](hinh-anh/bai5-truy-nguoc.svg)

**Test cũng là một dạng Description.** Acceptance tests từ module trước có lẽ là dạng mạnh nhất: một test viết tốt là **mô tả ý định không thể bị hiểu sai**, vì nó chỉ có pass hoặc không. Khi đưa AI một bộ test cùng prompt, bạn không chỉ nói nó build gì, mà còn nói **bạn sẽ biết nó thành công bằng cách nào**. Điều đó thay đổi kết quả nhận về.

**Trong module này** bạn sẽ viết mô tả chi tiết cho AI với dự án phòng khám: product requirement, technical spec, tests, prompts, và **lần đầu tiên trong khoá, bạn build**. Bạn demo cho một người đóng vai bệnh nhân và hỏi hai câu:

1. Test có pass không?
2. Người dùng có hài lòng không?

Nếu câu 1 là có mà câu 2 là không, đó **không phải thất bại**, mà là điều hữu ích nhất có thể xảy ra trong module này: test của bạn đã mô tả sai thứ cần mô tả, và giờ bạn biết chính xác nên tìm ở đâu trong chuỗi.

### 2. Key takeaways (theo trang bài học)

- Description Chain nối **user voice → requirement → technical spec → AI instruction**. Prompt engineering chỉ là một mắt xích.
- Builder là người phiên dịch ở mọi bước. **AI không thể nghe điều người dùng không nói.**
- Code chạy mà sản phẩm không chạy là Description failure. Tìm xem mắt xích nào ở phía trên đã gãy.
- **Tests là dạng Description chính xác nhất.** Test pass mà người dùng không vui nghĩa là bạn đã mô tả sai ý định.
- Mỗi bước đều có các phán đoán mà giai đoạn trước không làm hộ bạn.

### 3. Bài tập: The Clinic Wait Time Project, Part 2

Tiếp tục đúng chỗ bài trước dừng lại. Lấy ra **problem brief, delegation plan và acceptance tests** của bạn.

**Bước 1: Viết product requirement.** Một đoạn. Lấy nhu cầu người dùng từ problem brief và thu hẹp thành thứ đo được. **Mỗi tính từ phải là một quyết định bạn bảo vệ được.** Nếu viết "fast", hãy viết nhanh cỡ nào. Nếu viết "simple", hãy mô tả "simple" nghĩa là gì với một bệnh nhân đang kiểm tra bằng điện thoại ở bãi đỗ xe.

**Bước 2: Viết technical spec.** Nửa trang. Mô tả cái gì được build và cấu trúc ra sao: gọi tên các thành phần và cách chúng nói chuyện với nhau. **Dùng AI ở chế độ augmentation** ở bước này: chia sẻ product requirement, yêu cầu nó đề xuất một hướng kỹ thuật, rồi **phản biện** mọi điểm không hợp với ràng buộc của bạn.

**Bước 3: Siết lại tests.** Xem lại acceptance tests ở bài trước. Viết lại sao cho mỗi cái là thứ mà **code có thể pass hoặc fail**. Thêm **ít nhất hai edge case**: chuyện gì xảy ra khi phòng khám đóng cửa, khi không có dữ liệu, khi thời gian chờ bằng 0.

**Bước 4: Viết AI prompts và build.** Viết các chỉ dẫn biến spec thành code chạy được. Gồm ràng buộc, lựa chọn stack và tests của bạn. Build phiên bản đầu tiên.

**Bước 5: Demo.** Tìm một người bạn đóng vai bệnh nhân của phòng khám: họ có đứa con ốm và mười phút. Đưa sản phẩm cho họ và quan sát họ dùng. **Đừng giải thích gì, đừng giúp.** Test có pass không? Bệnh nhân có hài lòng không? Nếu hai câu trả lời không khớp nhau, bạn sẽ quay lại mắt xích nào trong chuỗi?

**Câu hỏi suy ngẫm cuối bài**

- Phép dịch nào trong Description Chain thấy tự nhiên nhất? Phép nào bạn hay làm vội?
- Trong buổi demo phòng khám, khoảng cách lớn nhất giữa điều bạn định và điều bạn của bạn trải nghiệm nằm ở đâu?

### 4. Bài tiếp theo

Bài 6, **Discernment for code**: chuyển từ description sang discernment. Bạn đã build được thứ chạy, giờ câu hỏi là nó có thực sự tốt không.

## Thuật ngữ

- **Description (theo nghĩa builder):** năng lực biến nhu cầu mơ hồ của con người thành chỉ dẫn chính xác để AI hành động, không chỉ là prompt engineering.
- **Description Chain:** user voice → product requirement → technical spec → AI instruction.
- **User voice:** điều một người thật sự nói. Nguyên liệu thô, đúng nhưng chưa build được.
- **Product requirement:** nhu cầu người dùng được thu hẹp thành thứ đo được, mỗi tính từ là một quyết định bảo vệ được.
- **Technical spec:** mô tả cái gì được build, cấu trúc ra sao và các thành phần giao tiếp thế nào.
- **AI instruction:** chỉ dẫn cụ thể cho AI, có ràng buộc, stack, hình dạng dữ liệu, edge case và test cần pass.
- **Description failure:** khi code chạy nhưng sản phẩm không đạt, do một mắt xích phía trên bị gãy.
- **User understanding / requirement / spec / prompt failure:** bốn loại thất bại tương ứng bốn mắt xích, dùng để lần ngược nguyên nhân.
- **Acceptance test (như một dạng Description):** mô tả ý định không thể hiểu sai vì chỉ có pass hoặc fail.
- **Augmentation mode:** chế độ bạn và AI cùng làm, như ở bước viết technical spec.

## Tài liệu đi kèm

Không có.

---

*Ghi chú: Bài thuộc khoá học bản quyền Anthropic 2026, phát triển cùng CodePath, dựa trên AI Fluency Framework của Prof. Rick Dakan và Prof. Joseph Feller, phát hành theo giấy phép CC BY-NC-SA 4.0. Nội dung video lấy từ transcript YouTube của video nhúng trong bài.*
