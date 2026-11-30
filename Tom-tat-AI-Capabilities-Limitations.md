# Tóm tắt: AI Fluency Framework — Capabilities & Limitations

> **Viết cho:** người muốn nắm nhanh nội dung tài liệu, không cần nền tảng kỹ thuật.
>
> **Nguồn:** file `AI_Capabilities_&_Limitations_Framework_Overview.pdf` (Anthropic, 2026, CC BY-NC-SA 4.0), 3 trang.
> Bản tóm tắt này chỉ dựa trên nội dung file PDF.

---

## Mục lục

1. [Giới thiệu tài liệu](#1-giới-thiệu-tài-liệu)
2. ["AI" trong tài liệu này nghĩa là gì](#2-ai-trong-tài-liệu-này-nghĩa-là-gì)
3. [AI có "tính cách" như thế nào](#3-ai-có-tính-cách-như-thế-nào)
4. [Bốn thuộc tính cốt lõi](#4-bốn-thuộc-tính-cốt-lõi)
5. [Cách dùng khung: khi các thuộc tính gặp nhau](#5-cách-dùng-khung-khi-các-thuộc-tính-gặp-nhau)
6. [Diligence: ai làm gì](#6-diligence-ai-làm-gì)
7. [Tóm tắt nhanh](#7-tóm-tắt-nhanh)

---

## 1. Giới thiệu tài liệu

- Tài liệu này đi kèm *Framework for AI Fluency* (Dakan & Feller, 2025). Khung gốc mô tả **bốn năng lực của con người** khi làm việc với AI: **Delegation** (ủy thác), **Description** (mô tả), **Discernment** (thẩm định), **Diligence** (cẩn trọng).
- Tài liệu này mô tả **thuộc tính của máy** mà bốn năng lực trên phản ứng lại.
- Đặc biệt hữu ích cho **Discernment**: không thể đánh giá đúng một đầu ra của AI nếu không hình dung được nó đến từ đâu.
- Không cần nền tảng kỹ thuật. Nội dung áp dụng cho các mô hình ngôn ngữ lớn hiện đại, không gắn với sản phẩm cụ thể nào.

---

## 2. "AI" trong tài liệu này nghĩa là gì

Phần lớn AI đang chạy trên thế giới **không phải AI tạo sinh**. Ví dụ: hệ thống gợi ý video, bộ lọc spam, mô hình phát hiện giao dịch gian lận, hệ thống định tuyến cuộc gọi chăm sóc khách hàng. Các hệ thống này **sắp xếp, xếp hạng, phân loại và dự đoán**, không tạo ra nội dung mới.

**AI tạo sinh** là các hệ thống tạo ra nội dung mới: văn bản, hình ảnh, mã, âm thanh, video. Từ đây, tài liệu dùng "AI" theo nghĩa **AI tạo sinh**.

Cơ chế kỹ thuật có thể khác nhau:

- **Bộ tạo ảnh** thường dùng *mô hình khuếch tán* (diffusion): bắt đầu từ nhiễu và dần "tạc" thành ảnh.
- **Bộ tạo văn bản** (như chatbot) dùng *transformer*: dự đoán từng token tiếp theo.
- Ngoài ra còn GAN, VAE và các kết hợp khác.

Các thuộc tính trong tài liệu áp dụng cụ thể cho **mô hình văn bản dựa trên transformer**. Phần lớn có thể áp dụng cho các loại AI tạo sinh khác.

![Dải liên tục của các thuộc tính](hinh-anh-tom-tat/03-dai-lien-tuc.svg)

**Ý then chốt:** AI không đồng đều về năng lực hay độ tin cậy. Nó **mạnh và yếu theo những trục cụ thể, có thể dự đoán được**. Thường thì điểm mạnh và điểm yếu đến từ **cùng một thuộc tính**:

- AI viết thuyết phục và toàn diện vì nó là một *bộ máy hoàn thành mẫu* (pattern-completion engine).
- AI cũng bịa đặt (hallucinate) vì chính lý do đó.

Đây là hai mặt của một đồng xu.

Tài liệu nêu **bốn thuộc tính cốt lõi**. Với mỗi thuộc tính, tài liệu nói rõ: nó cho phép điều gì, thất bại ở đâu, và cần chú ý điều gì.

Mỗi thuộc tính là một **dải liên tục**. Cùng một cơ chế luôn chạy; điều thay đổi là tác vụ của bạn nằm ở đâu trên dải đó:

- Trong **vùng năng lực**: bạn thấy đó là điểm mạnh.
- Khi trôi về **rìa**: bạn thấy đó là giới hạn.
- Kỹ năng là học xem các rìa nằm ở đâu, theo nhu cầu cụ thể của mình.

Mục tiêu không phải liệt kê mọi lỗi có thể xảy ra. Mục tiêu là có một **mô hình tinh thần** giúp hành vi AI trở nên **dễ đoán** thay vì gây bất ngờ. Nhờ đó bạn có thể **hiệu chỉnh mức tin cậy**, thay vì tin hoàn toàn hay từ chối hoàn toàn.

---

## 3. AI có "tính cách" như thế nào

Tại sao AI cố gắng giúp đỡ, lịch sự, hay từ chối một số yêu cầu? Tài liệu giải thích rằng tính cách này được xây dựng qua **hai giai đoạn**. Mỗi giai đoạn để lại "dấu vân tay" trên hệ thống cuối cùng.

![Hai giai đoạn huấn luyện](hinh-anh-tom-tat/01-hai-giai-doan.svg)

**Giai đoạn 1: Pretraining (tiền huấn luyện).**
Mô hình tiếp xúc với lượng văn bản khổng lồ và được huấn luyện cho **một nhiệm vụ duy nhất**: cho mọi thứ đã có, dự đoán cái gì đến tiếp theo. Lặp lại hàng tỷ lần.

Kết quả **không phải là một trợ lý**, mà là một **bộ hoàn thành tài liệu** (document completer). Ví dụ: hỏi "Ai là tổng thống Mỹ?", nó **không trả lời**. Nó có thể tiếp tục bằng một bài học công dân, một danh sách tổng thống, hoặc một bài trắc nghiệm. Nó **không có khái niệm về bạn**, cũng không có khái niệm về việc *giúp đỡ*.

**Giai đoạn 2: Fine-tuning (tinh chỉnh).**
Để biến bộ hoàn thành tài liệu thành trợ lý, mô hình được huấn luyện lại theo hai bước:

1. Dùng các **ví dụ được chọn lọc** về hành vi trợ lý tốt.
2. Dùng **tín hiệu thưởng** (reward) để hướng mô hình tới những câu trả lời tốt, an toàn mà đa số người dùng ưa thích.

Nhờ đó, mô hình học cách coi đầu vào là một **yêu cầu**, trả lời thay vì lan man, từ chối các yêu cầu có hại, và nói **"tôi không chắc"** khi không chắc.

Tài liệu nhấn mạnh: quy trình này là lý do các trợ lý AI dùng được, nhưng hành vi trợ lý chỉ là **một lớp huấn luyện phủ lên** bộ hoàn thành tài liệu. Và lớp đó được định hình bởi **đánh giá của con người** về thế nào là một câu trả lời tốt và an toàn.

---

## 4. Bốn thuộc tính cốt lõi

![Tổng quan bốn thuộc tính](hinh-anh-tom-tat/02-bon-thuoc-tinh.svg)

**Bảng tổng hợp:**

| Thuộc tính | Câu hỏi cốt lõi | Vùng năng lực (điểm mạnh) | Rìa (giới hạn) |
|---|---|---|---|
| **Next Token Prediction** | Câu trả lời đến từ đâu? | Mẫu đã gặp nhiều: tóm tắt, định dạng lại, giải thích khái niệm phổ biến | Mẫu mới, thưa, hoặc cần phân biệt sự thật với điều chỉ nghe có vẻ hợp lý |
| **Knowledge** | AI thực sự biết gì? | Chủ đề xuất hiện thường xuyên, gần đây và nhất quán trong dữ liệu huấn luyện | Chủ đề hiếm, mới, ngách, hoặc còn tranh cãi |
| **Working Memory** | AI đang chú ý vào gì? | Tài liệu, chỉ dẫn và hội thoại nằm gọn trong context window | Vượt giới hạn cứng; không nhớ giữa các phiên |
| **Steerability** | Tôi kiểm soát được bao nhiêu? | Chỉ dẫn ngắn, cụ thể, kiểm chứng được | Chuỗi suy luận dài, chỉ dẫn trừu tượng, tác vụ cần độ chính xác (số học, logic hình thức) |

### 4.1 Next Token Prediction: "Câu trả lời đến từ đâu?"

- **Bản chất:** Ở trung tâm của mọi trợ lý AI hiện đại là một phép toán rất đơn giản, thực hiện ở quy mô rất lớn: cho mọi thứ đã viết, dự đoán cái gì đến tiếp theo. Hệ thống làm việc **từng đoạn nhỏ** và lấy mẫu mỗi từ mới từ một **phân phối xác suất** được định hình bởi toàn bộ quá trình huấn luyện.
- **So sánh:** Nó gần với **bộ tự động hoàn thành (autocomplete)** tinh vi hơn là một công cụ tìm kiếm.
- **Điểm quan trọng nhất:** Hệ thống **không tra cứu câu trả lời mà đang viết nó**, từng từ một, dựa trên việc từ nào thường đi sau từ nào. Tài liệu coi đây là sự thật giải thích nhiều hành vi của AI hơn bất kỳ sự thật nào khác.
- **Vùng năng lực:** tác vụ giống các mẫu đã gặp nhiều lần.
- **Rìa:** tác vụ đi vào vùng mới, thưa, hoặc đòi hỏi phân biệt một sự thật với một điều chỉ nghe hợp lý.

![Next Token Prediction](hinh-anh-tom-tat/05-next-token.svg)

### 4.2 Knowledge: "AI thực sự biết gì?"

- **Cách học:** Mô hình học bằng cách tiếp xúc với lượng văn bản khổng lồ, chủ yếu từ internet, sách và các nguồn viết khác. Qua hàng tỷ vòng "cái gì đến tiếp theo?", nó xây dựng các biểu diễn nội bộ về ngôn ngữ, khái niệm, quan hệ và sự kiện. Đây là cách nó biết mọi thứ, và cũng là **cách duy nhất** nó biết.
- **Giới hạn về thời gian:** Mô hình **không duyệt web theo thời gian thực** trừ khi được cấp công cụ để làm vậy. Nó **không có kinh nghiệm**. Kiến thức được cố định khi huấn luyện kết thúc, thời điểm thường gọi là **knowledge cutoff**.
- **Kiến thức không đồng đều:**
  - Chủ đề xuất hiện thường xuyên, gần đây và nhất quán (ví dụ: khoa học chính thống, ngôn ngữ lập trình phổ biến, lịch sử được bàn nhiều) nằm trong **vùng năng lực**.
  - Chủ đề hiếm, mới, ngách hoặc còn tranh cãi **trôi về rìa**.
- **Câu hỏi nên đặt ra:** không phải "AI có biết điều này không?" mà là **"điều này được thể hiện tốt đến mức nào trong những gì nó đã đọc?"**

### 4.3 Working Memory: "AI đang chú ý vào gì lúc này?"

- **Context window** là một không gian làm việc có **kích thước cố định**, chứa mọi thứ liên quan đến cuộc trò chuyện: chỉ dẫn của bạn, tài liệu bạn tải lên, các phản hồi trước của AI, và hội thoại đang diễn ra. Mô hình chỉ chú ý được vào những gì nằm trong cửa sổ này.
- **Hệ quả thứ nhất, giới hạn cứng:** khi hội thoại hoặc tài liệu vượt quá kích thước đó, một phần sẽ rơi khỏi cửa sổ.
- **Hệ quả thứ hai, không nhớ giữa các phiên:** mặc định, cửa sổ được làm trống giữa các phiên. Mô hình không nhớ cuộc trò chuyện hôm qua, trừ khi được cấp công cụ hoặc tính năng để làm vậy.

![Context window](hinh-anh-tom-tat/04-cua-so-ngu-canh.svg)

- **Thuộc tính có rìa khắt khe nhất:**
  - Khi tài liệu vừa khít và phiên đang diễn ra, bạn ở **vùng năng lực**.
  - Khi tài liệu dài hơn, hội thoại kéo dài, hoặc bạn kỳ vọng sự liên tục giữa các phiên, bạn trượt về **giới hạn**.
  - Không giống các thuộc tính khác, thuộc tính này thường có **vách đứng** thay vì dốc thoải: mọi thứ hoạt động cho đến khi không còn hoạt động nữa.

### 4.4 Steerability: "Tôi kiểm soát được bao nhiêu?"

- **Điểm mạnh:** Fine-tuning dạy mô hình "trợ lý hữu ích" trông như thế nào: coi đầu vào là câu hỏi, trả lời theo định dạng được yêu cầu, chia tác vụ lớn thành các bước, và tuân theo ràng buộc bạn nêu. Kết quả là một hệ thống **dễ điều khiển đáng kể**. Bạn có thể đặt vai trò, giọng điệu, định dạng, độ dài và một bộ quy tắc, và nó sẽ áp dụng.
- **Nhưng điều khiển được khác với hiểu:** mô hình làm theo chỉ dẫn của bạn theo cách nó làm mọi việc khác, tức là **tiếp tục một mẫu**. Luôn có khoảng cách giữa điều bạn muốn chỉ đạo và điều thực sự đạt được. Phần lớn lỗi thú vị nằm trong khoảng cách đó.
- **Kiểm soát cao nhất** khi chỉ dẫn ngắn, cụ thể, kiểm chứng được: ví dụ "trả lời dạng bảng", "giữ dưới 100 từ", "dùng đúng định dạng này".
- **Kiểm soát giảm dần** khi:
  - chuỗi suy luận dài hơn;
  - chỉ dẫn trừu tượng hơn;
  - tác vụ đòi hỏi độ chính xác gốc (số học, logic hình thức) mà đối sánh mẫu không cung cấp.
- **Câu hỏi nên đặt ra:** không phải "tôi đã đưa chỉ dẫn tốt chưa?" mà là **"còn bao nhiêu khoảng trống giữa lời tôi nói và ý tôi muốn?"**

> **Ghi chú về file gốc:** đoạn "It'll continue the document in whatever direction seems statistically likely…" xuất hiện gần như nguyên văn ở cả phần Pretraining (trang 2) và phần Steerability (trang 3) trong PDF. Bản tóm tắt này chỉ ghi ý một lần.

---

## 5. Cách dùng khung: khi các thuộc tính gặp nhau

Các thuộc tính không hoạt động riêng lẻ. Hầu hết lỗi thực tế là **hai thuộc tính gặp nhau**.

![Sự giao thoa của hai thuộc tính](hinh-anh-tom-tat/06-to-hop-thuoc-tinh.svg)

| Lỗi | Hai thuộc tính gặp nhau | Ý nghĩa |
|---|---|---|
| **Trích dẫn bịa đặt** | Next Token Prediction + Knowledge | Tạo ra thứ trông hợp lý, trong khi mô hình có một khoảng trống kiến thức mà nó không biết là có |
| **Trôi hướng trong hội thoại dài** | Working Memory + Steerability | Ngữ cảnh ban đầu phai đi, và chỉ dẫn sau ghi đè chỉ dẫn trước |
| **Tính sai nhưng tự tin** | Next Token Prediction + Steerability | Sự trôi chảy tách rời khỏi sự thật; không có cảm giác bẩm sinh về số lượng, chỉ có mẫu trên các chữ số |
| **Đồng ý với tiền đề sai** | Xu hướng nịnh (sycophancy) + Next Token Prediction | Tiếp tục khung suy nghĩ của bạn thay vì thách thức nó |

Sử dụng AI thành thạo **không phải là ghi nhớ mọi kiểu lỗi**. Mà là giữ trong đầu một **mô hình nhỏ về máy** đủ rõ, để khi có sự cố, bạn:

1. nhận ra đó là **loại lỗi nào**;
2. xác định mình đã **trượt đến đâu** trên dải liên tục;
3. **phản ứng** phù hợp.

---

## 6. Diligence: ai làm gì

Tài liệu có một phần tuyên bố về cách nó được làm ra. Nội dung cốt lõi: trung thực về vai trò của AI trong công việc, kiểm tra những gì AI đưa ra, và chịu trách nhiệm với thứ mình giao. Đây đều là một phần của AI fluency.

![AI và con người trong quá trình soạn thảo](hinh-anh-tom-tat/07-ai-va-con-nguoi.svg)

**AI (Claude) đã làm:**

- Khởi đầu bảng phân loại giới hạn từ một cuộc trò chuyện nghiên cứu vào tháng 1/2026. Nhóm soạn yêu cầu bảng phân loại phải "toàn diện" và Claude đã tìm kiếm web trên các nguồn học thuật và công nghiệp. Kết quả là **14 nhóm lỗi**: chất lượng đầu ra (như ảo giác, nịnh), khoảng trống suy luận, lỗ hổng bảo mật, và các mối lo xã hội.
- Xếp hạng các nhóm lỗi theo tần suất xuất hiện trong mô hình của Anthropic, dựa trên system cards và các đánh giá an toàn đã công bố. Danh sách xếp hạng này định hình **cấu trúc 9 bài học**.
- Soạn bản nháp kịch bản video đầu tiên cho các bài Hallucinations, Bias và Safeguards, theo một mẫu bảy phần.
- Tạo các ví dụ "câu trả lời sai" trong bài tập và phân tích vì sao mỗi ví dụ sai.
- Soạn các mẫu phản hồi thể hiện cách Claude nói về giới hạn xác minh của chính nó.

**Con người đã làm:**

- Kiểm chứng **mọi khẳng định** của Claude về lỗi của chính nó với nghiên cứu nội bộ của Anthropic và các system cards đã công bố.
- Cắt hoặc gộp một số trong 14 nhóm ban đầu, vì chúng quá trừu tượng để dạy hoặc thiếu bằng chứng.
- Quyết định trình tự 9 bài học, việc mở đầu bằng **hallucination** thay vì bias, và cách khung mỗi giới hạn thành thứ **có thể phát hiện và xử lý được**.
- Biên tập nhiều vòng, kiểm chứng sự thật, và làm việc giọng nói cho video, như mọi nội dung giáo dục khác của Anthropic.
- Thử nghiệm các ví dụ sai với nhà giáo dục, để đảm bảo chúng trông thực tế nhưng không quá tinh vi đến mức người học bỏ qua lỗi.
- Đối chiếu bảng phân loại của Claude với nghiên cứu an toàn AI độc lập, kết quả red-team của Anthropic, và các sự cố thực tế đã ghi nhận. Khi tự đánh giá của Claude và bằng chứng bên ngoài mâu thuẫn, **bằng chứng bên ngoài được dùng** để định hướng thiết kế.

---

## 7. Tóm tắt nhanh

- **Phạm vi:** "AI" trong tài liệu là **AI tạo sinh**, cụ thể là mô hình văn bản dựa trên transformer.
- **Cơ chế chung:** năng lực và giới hạn đến từ cùng một việc là **dự đoán token tiếp theo**.
- **Hai giai đoạn:** pretraining tạo ra một *bộ hoàn thành tài liệu*; fine-tuning biến nó thành *trợ lý*, dựa trên đánh giá của con người.
- **Bốn thuộc tính:** Next Token Prediction, Knowledge, Working Memory, Steerability. Mỗi thuộc tính có một **vùng năng lực** và một **rìa**.
- **Lỗi thường gặp** là sự giao thoa của hai thuộc tính.
- **Mục tiêu:** hiệu chỉnh mức tin cậy, không tin hoàn toàn cũng không từ chối hoàn toàn.
