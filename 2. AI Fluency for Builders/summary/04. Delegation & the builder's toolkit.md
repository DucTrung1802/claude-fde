# Delegation & the builder's toolkit

> **Nguồn:** https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders/486159 · Khoá: AI Fluency for Builders · Bài 4/10
> **Gồm:** văn bản + video "Delegation & the builder's toolkit" (trang ghi 5 phút, video thực tế 4:32, có transcript đầy đủ trên YouTube) + widget tương tác "The Builder's Toolkit" (6 bước, đã xem đủ) + bài tập "The Clinic Wait Time Project, Part 1" (3 deliverable). Thời lượng ước tính của bài: 45 phút. Không có tài liệu tải xuống.

## Tóm tắt nhanh

- **Delegation không phải câu hỏi "có nên dùng AI ở đây không?"** mà là: "Tôi có một vấn đề của khách hàng, làm sao phân rã nó và AI giữ vai trò gì ở từng bước?"
- Builder có **6 capability trong toolkit**: **Empathy, Design, Architecture, Implementation, Judgment, Shipping**.
- AI **mạnh nhất ở giữa** (Implementation), **yếu nhất ở hai rìa** (Empathy, Judgment, và phần Shipping mà AI chỉ hỗ trợ). Phần việc của con người nằm ở các rìa, và giá trị cũng nằm ở đó.
- **Viết acceptance tests trước khi có code**: chúng cho bạn và AI một định nghĩa chung về "done".
- AI càng đẩy nhanh implementation thì **giá trị của bạn càng dịch sang việc đặt khung vấn đề và nâng chuẩn chất lượng**.
- Bài tập xuyên suốt khoá (Clinic Wait Time Project) bắt đầu ở đây và **không viết dòng code nào**.

## Mục tiêu bài học

Sau bài này bạn có thể:

- Giới thiệu builder's toolkit và chỗ AI tạo giá trị ở từng giai đoạn.
- Giải thích vì sao delegate implementation thì an toàn còn delegate judgment thì không.
- Viết acceptance tests để định nghĩa "done" trước khi có bất kỳ dòng code nào.

## Nội dung chính

### 1. Video "Delegation & the builder's toolkit"

**Điểm xuất phát.** Phần khó không phải là bắt AI viết code, mà là **biết mình muốn AI viết code gì**. Nhiều người coi delegate cho AI là câu hỏi có/không, nhưng với builder, biết chính xác **delegate cái gì và như thế nào** phức tạp hơn nhiều. Khách hàng đến với một vấn đề: bạn phân rã nó thành thứ build được ra sao, và AI giữ vai trò gì ở mỗi giai đoạn?

**Khung nhìn hữu ích.** Hãy tưởng tượng mình là lead của dự án và AI là team của bạn. Một lead giỏi không chỉ giao việc. Họ:

- đặt khung vấn đề để mọi người hiểu đang giải quyết gì;
- đặt mục tiêu để team biết "tốt" trông thế nào;
- quyết định làm gì trước;
- và quan trọng nhất, biết quyết định nào mình phải tự ra và quyết định nào giao đi.

Đó là Delegation theo nghĩa của builder, và nó bắt đầu từ rất lâu trước khi có code.

**Sáu capability của builder's toolkit.** AI giúp được cả sáu, nhưng mạnh ở một số và yếu ở một số khác. Biết sự khác biệt là phần quan trọng của AI fluency cho builder.

| # | Capability | Câu hỏi cốt lõi | Vai trò của AI |
|---|---|---|---|
| 1 | **Empathy** | Người mình build cho thực sự cần gì? Không phải điều họ nói muốn, mà điều thực sự giúp ích cho công việc của họ. | **Yếu.** Bạn nói chuyện với người dùng và quan sát điều làm họ bực. AI giúp sắp xếp thứ bạn học được, nhưng không thể ngồi cạnh một lễ tân phòng khám và nhận ra cô ấy kiểm tra điện thoại 40 lần mỗi ngày vì bệnh nhân liên tục gọi hỏi thời gian chờ. Quan sát đó hoàn toàn thuộc về bạn. |
| 2 | **Design** | Nên build cái gì, và vì sao? Cân nhắc đánh đổi, đặt cược, quyết định điều gì quan trọng. | **Trung bình.** Ví dụ: nên là tin nhắn hay trang web? Hiển thị thời gian chờ chính xác hay theo khoảng? Đó là các quyết định phán đoán. AI chỉ sinh được các phương án, còn phán đoán phương án nào phù hợp là của bạn. |
| 3 | **Architecture** | Hệ thống nên được cấu trúc ra sao? Các mảnh ghép là gì, khớp nhau thế nào? | **Trung bình.** AI biết các pattern, đã "thấy" cả nghìn hệ thống giống thứ bạn đang phác, nhưng không biết ràng buộc, kỹ năng của team, hay điều bạn cần thay đổi sau sáu tháng. **"Human plus AI" hoạt động rất tốt ở đây.** |
| 4 | **Implementation** | Viết code thực tế. | **Mạnh nhất.** Khi đã biết mình build gì và cấu trúc ra sao, AI viết được code chạy được một cách hiệu quả. Đây là capability nên **delegate quyết liệt nhất**. Nhưng nếu vào giai đoạn này mà chưa có test và mốc thành công được định nghĩa rõ, nhiều khả năng bạn đã bỏ sót một bước. |
| 5 | **Judgment** | Nó có thực sự chạy không? Có thực sự tốt không? Bạn có dám đặt tên mình lên nó không? | **Yếu.** AI sẽ nói code chạy, nhưng không nói được trải nghiệm có "đúng" không, edge case có quan trọng không, hay bạn đã giải quyết một vấn đề thật chưa. Judgment cần chuyên môn, tiêu chuẩn và góc nhìn của bạn. |
| 6 | **Shipping** | Đưa tới người dùng thật và học từ những gì xảy ra: giao tiếp, đo lường, lặp lại. | **Trung bình / hỗ trợ.** AI soạn được release notes nhưng không "đọc được không khí" khi người dùng do dự trước khi bấm. |

![Builder's toolkit: mức mạnh yếu của AI ở từng capability](hinh-anh/bai4-toolkit.svg)

**Hình dạng của danh sách.** Implementation nằm giữa và là nơi AI mạnh nhất. Empathy, Judgment và Shipping nằm ở các rìa, nơi AI yếu nhất (theo cách video nói). **Đây là insight chính của khoá: AI mạnh nhất ở giữa toolkit, yếu nhất ở các rìa. Các rìa là nơi công việc của con người nằm, và là nơi giá trị nằm.**

**Delegation tốt trông như thế nào trong thực tế**

- Dành thời gian thật sự ở đầu dự án để làm rõ bạn build cho ai và định nghĩa thành công nghĩa là gì.
- Kiểm tra kết quả một cách hoài nghi, và giữ các quyết định phán đoán trong tay mình.

**Cám dỗ cần tránh.** Khi có công cụ viết code tức thì, ta dễ nhảy thẳng vào build và coi empathy với design là chi phí phụ. **Hãy cưỡng lại.** AI làm implementation càng nhanh, giá trị của bạn càng dịch sang mọi thứ xung quanh nó. Builder thành công trong kỷ nguyên này không phải người prompt nhanh nhất, mà là người đặt khung vấn đề rõ ràng, biết "tốt" trông thế nào trước khi bắt đầu, và phân biệt được **code chạy được** với **code có ý nghĩa**.

### 2. Widget tương tác "The Builder's Toolkit"

Thanh trượt 6 bước với chú thích "▼ AI is strongest here" trỏ vào **Implementation**. Nội dung từng bước:

| Bước | Capability | Mức AI | Mô tả trên widget |
|---|---|---|---|
| 1/6 | Empathy | **AI WEAK** | Hiểu bạn build cho ai. AI có thể đưa ra dữ liệu và persona, nhưng không thể "cảm" được khoảng trống. |
| 2/6 | Design | **AI MODERATE** | Chuyển nhu cầu người dùng thành một trải nghiệm đáng có. AI sinh pattern nhanh, còn bạn mang gu thẩm mỹ và ngữ cảnh. |
| 3/6 | Architecture | **AI MODERATE** | Cấu trúc một hệ thống chịu được điều kiện thực. AI biết các pattern phổ biến, còn ràng buộc của bạn là việc của bạn nêu rõ. |
| 4/6 | Implementation | **AI STRONG** | Viết, debug và lặp lại trên code. Đây là chỗ AI thực sự xuất sắc, hãy delegate thoải mái. |
| 5/6 | Judgment | **AI WEAK** | Quyết định điều gì là đúng, đủ tốt và đáng ship. AI có thể liệt kê phương án nhưng không thể sở hữu quyết định. |
| 6/6 | Shipping | **AI MODERATE** | Đưa tới người dùng và lặp lại. AI tự động hoá các bước, còn trách nhiệm là của bạn. |

*Ghi chú:* widget xếp Shipping ở mức "moderate", trong khi video nói "Empathy, judgment, and shipping sit at the edges, and that's where AI is the weakest". Hai nguồn hơi khác nhau về mức độ; điểm chung là trách nhiệm ở Shipping thuộc về bạn.

### 3. Key takeaways (theo trang bài học)

- Delegation nghĩa là **phân rã vấn đề trước**, rồi mới quyết định AI xử lý gì ở mỗi bước.
- **Viết acceptance tests trước code.** Chúng cho bạn và AI một định nghĩa chung về "done".
- Khi AI đẩy nhanh implementation, giá trị của bạn chuyển sang đặt khung vấn đề và nâng chuẩn chất lượng.

### 4. Bài tập: The Clinic Wait Time Project, Part 1

Dự án này **xuyên suốt cả khoá**: bạn sẽ quay lại ở mọi bài và cuối cùng build ra thứ thật. Nhưng ở bài này **bạn không viết code nào, và đó là chủ ý**.

**Kịch bản:** một phòng khám cộng đồng cần cách để bệnh nhân kiểm tra thời gian chờ trước khi đến. Chỉ có vậy. Việc của bạn trong buổi này là làm phần việc **trước khi build**, và tạo ra 3 deliverable.

**Deliverable 1: Problem Brief (tối đa một trang).** Trả lời bằng ngôn ngữ đơn giản:

- **Người dùng là ai?** Cụ thể: bệnh nhân thì đúng, nhưng bệnh nhân nào? Nhân viên thì sao? Ai khác chạm vào hệ thống này?
- **Họ thực sự cần gì?** Không phải "một công cụ kiểm tra thời gian chờ", mà là kết quả họ hy vọng đạt được.
- **Một giải pháp tuyệt vời cho cảm giác thế nào khi dùng?** Mô tả trải nghiệm, không phải danh sách tính năng.
- **Ràng buộc thực tế là gì?** Ngân sách, kỹ năng kỹ thuật của phòng khám, việc bệnh nhân có thiết bị hay không, yêu cầu về quyền riêng tư.

**Deliverable 2: Delegation Plan.** Ánh xạ việc build vào **6 capability** của toolkit. Với mỗi capability, chọn chế độ cộng tác AI phù hợp nhất trong 3 chế độ:

- **Automation:** AI làm, bạn kiểm tra.
- **Augmentation:** bạn và AI cùng làm.
- **Agency:** AI hoạt động với mức tự chủ trong ranh giới do bạn đặt.

Trình bày bằng một bảng đơn giản: 6 hàng, mỗi hàng một capability.

![Ba chế độ cộng tác với AI trong Delegation Plan](hinh-anh/bai4-ba-che-do.svg)

**Deliverable 3: Acceptance Tests.** Viết **5 đến 7 câu** định nghĩa "done". Mỗi câu phải đủ cụ thể để một người lạ có thể cho biết sản phẩm hoàn thiện **đạt hay không đạt**.

- Tốt: *"A patient with a basic smartphone can find the current wait time in under 30 seconds without creating an account."*
- Tệ: *"The system is easy to use."*

**Câu hỏi suy ngẫm cuối bài**

- Ở một dự án trước đây, bạn dành nhiều thời gian nhất cho capability nào trong sáu cái? Đáng lẽ bạn nên dành nhiều hơn ở đâu?
- Nếu ngày mai implementation gần như miễn phí, giá trị của bạn với tư cách builder đến từ đâu?

### 5. Bài tiếp theo

Bài 5, **Description & building great things**: chuyển từ delegation sang description. Bạn đã quyết định build gì và ai làm gì, giờ cần truyền đạt đủ rõ để AI thực sự thực thi được.

## Thuật ngữ

- **Delegation (theo nghĩa builder):** phân rã vấn đề của khách hàng và quyết định vai trò của AI ở từng bước, bắt đầu trước khi có code.
- **Builder's toolkit:** sáu capability: Empathy, Design, Architecture, Implementation, Judgment, Shipping.
- **Empathy:** hiểu người dùng thực sự cần gì, không chỉ điều họ nói muốn.
- **Design:** quyết định nên build gì và vì sao, cân nhắc đánh đổi.
- **Architecture:** cấu trúc hệ thống: các thành phần và cách chúng khớp nhau.
- **Implementation:** viết, debug, lặp lại code. Nơi AI mạnh nhất.
- **Judgment:** quyết định cái gì đúng, đủ tốt và đáng ship. Phải do bạn sở hữu.
- **Shipping:** đưa sản phẩm tới người dùng, đo lường và lặp lại.
- **Acceptance tests:** các phát biểu cụ thể, kiểm được đạt/không đạt, định nghĩa "done" trước khi viết code.
- **Automation:** chế độ cộng tác trong đó AI làm, bạn kiểm tra.
- **Augmentation:** chế độ cộng tác trong đó bạn và AI cùng làm.
- **Agency:** chế độ cộng tác trong đó AI hoạt động với mức tự chủ bên trong ranh giới bạn đặt.
- **Problem Brief:** tài liệu tối đa một trang mô tả người dùng, nhu cầu, trải nghiệm mong muốn và ràng buộc.
- **Delegation Plan:** bảng 6 hàng ánh xạ sáu capability với chế độ cộng tác AI.

## Tài liệu đi kèm

Không có.

---

*Ghi chú: Bài thuộc khoá học bản quyền Anthropic 2026, phát triển cùng CodePath, dựa trên AI Fluency Framework của Prof. Rick Dakan và Prof. Joseph Feller, phát hành theo giấy phép CC BY-NC-SA 4.0. Nội dung video lấy từ transcript YouTube của video nhúng trong bài. Nội dung widget được đọc bằng cách bấm qua từng bước trên trang.*
