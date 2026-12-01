# AI capabilities & limitations

> **Nguồn:** https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders/485882 · Khoá: AI Fluency for Builders · Bài 3/10
> **Gồm:** văn bản + video "What is generative AI" (trang ghi 12 phút, video thực tế 11:41, có transcript đầy đủ trên YouTube) + 1 bài tập 3 phần (Testing the edges). Thời lượng ước tính của bài: 25 phút. Không có tài liệu tải xuống.

## Tóm tắt nhanh

- **Generative AI tạo ra nội dung mới**, thay vì chỉ phân tích dữ liệu có sẵn (ví dụ: AI truyền thống phân loại email là spam hay không, còn generative AI viết ra một email hoàn toàn mới).
- LLM hiện đại ra đời nhờ **3 bước phát triển**: kiến trúc **transformer** (2017), lượng **dữ liệu** số khổng lồ và **sức mạnh tính toán** lớn.
- Huấn luyện có **2 giai đoạn**: **pre-training** (học pattern từ hàng tỷ ví dụ bằng cách dự đoán token tiếp theo) rồi **fine-tuning** (học làm theo chỉ dẫn, hữu ích, tránh nội dung có hại).
- **Điểm mạnh:** linh hoạt qua nhiều tác vụ, giữ được mạch hội thoại, dùng được công cụ bên ngoài.
- **Giới hạn:** knowledge cutoff, hallucination, context window hữu hạn, non-deterministic, suy luận phức tạp chưa ổn định, và có thể thiếu quyền truy cập dữ liệu hay công cụ cần thiết.
- Ứng dụng hiệu quả nhất kết hợp **phán đoán, sáng tạo, giám sát của con người** với **tốc độ và quy mô của AI**.

## Mục tiêu bài học

Sau bài này bạn có thể:

- Định nghĩa generative AI và giải thích nó khác các loại AI khác thế nào.
- Giải thích ba bước phát triển làm nên LLM hiện đại.
- Chỉ ra điều AI hiện tại làm tốt và những chỗ nó thường xuyên yếu.

## Nội dung chính

### 1. Video "What is generative AI" (diễn giả: Kyra, education team của Anthropic)

#### Generative AI là gì

- Là hệ thống AI **tạo nội dung mới** thay vì chỉ phân tích dữ liệu hiện có. Đây là bước chuyển cơ bản về năng lực của AI.
- **LLM (Large Language Model)**, như các model Claude của Anthropic, là một loại generative AI nổi bật. Gọi là *language model* vì được huấn luyện để dự đoán và sinh ngôn ngữ con người, và gọi là *large* vì chứa hàng tỷ **parameters** (các giá trị toán học quyết định cách model xử lý thông tin, hơi giống các kết nối synapse trong não).

#### Ba bước phát triển hội tụ

1. **Đột phá về thuật toán và kiến trúc:** neural network đã tồn tại về mặt khái niệm hàng chục năm, nhưng **kiến trúc transformer (2017)** là bước ngoặt. Nó xử lý tốt chuỗi văn bản và giữ được quan hệ giữa các từ trong đoạn dài, điều then chốt để hiểu ngôn ngữ và ngữ cảnh.
2. **Bùng nổ dữ liệu số:** nguyên liệu huấn luyện. LLM như Claude học từ website, code repository và các văn bản khác đại diện cho tri thức và giao tiếp của con người, giúp model có hiểu biết rộng và tinh tế về ngôn ngữ lẫn khái niệm.
3. **Sức mạnh tính toán tăng vọt:** phần cứng chuyên dụng như **GPU** và **TPU**, cùng mạng tính toán phân tán (clusters), cho phép huấn luyện các model phức tạp trên lượng dữ liệu đó.

**Scaling laws:** tổ hợp ba yếu tố trên dẫn tới phát hiện thực nghiệm rằng model càng lớn, được huấn luyện trên càng nhiều dữ liệu với càng nhiều tính toán thì hiệu năng cải thiện theo cách có thể dự đoán. Điều bất ngờ hơn: các **năng lực mới nổi lên (emergent capabilities)** khi model lớn dần, những khả năng không ai lập trình tường minh, như lập luận từng bước hay thích nghi với tác vụ mới chỉ với ít chỉ dẫn.

![Ba bước phát triển làm nên LLM hiện đại](hinh-anh/bai3-ba-buoc-phat-trien.svg)

#### Hai giai đoạn huấn luyện

1. **Pre-training:** LLM phân tích pattern trong hàng tỷ ví dụ văn bản, học quan hệ thống kê giữa từ, cụm từ và khái niệm, tạo thành một "bản đồ" ngôn ngữ và tri thức. Cách làm: cho model xem văn bản và yêu cầu dự đoán phần tiếp theo, lặp đi lặp lại cho đến khi dự đoán dần chính xác. Kết thúc pre-training, model là một "**literal document completer**" rất giỏi, tức là hoàn thiện văn bản theo nghĩa đen.
2. **Fine-tuning:** huấn luyện thêm để model biết làm theo chỉ dẫn, đưa ra phản hồi hữu ích và tránh sinh nội dung có hại. Thường dùng **phản hồi của con người** và **reinforcement learning** (dùng phần thưởng và hình phạt để định hướng hành vi). Với model của Anthropic, mục tiêu là **helpful, honest, harmless**.

#### Khi bạn dùng model

- Bạn đưa vào một **prompt**, là đoạn văn bản model đọc rồi viết tiếp dựa trên pattern đã học. Model **không truy xuất câu trả lời viết sẵn từ cơ sở dữ liệu**, mà sinh văn bản mới đi tiếp một cách thống kê từ những gì bạn viết.
- **Context window** là giới hạn lượng thông tin model xét được cùng lúc, có thể coi là "bộ nhớ làm việc" của AI. Nó gồm prompt của bạn, phản hồi của AI và mọi thông tin khác đã chia sẻ trong hội thoại. Model không dùng được nội dung nằm ngoài context window nếu thiếu công cụ chuyên biệt như web search.

![Hai giai đoạn huấn luyện và khi bạn dùng model](hinh-anh/bai3-hai-giai-doan.svg)

**Ba đặc tính làm generative AI mạnh:** (1) xử lý lượng thông tin khổng lồ trong lúc huấn luyện, (2) **in-context learning**: thích nghi với tác vụ mới từ chỉ dẫn hoặc ví dụ ngay trong prompt, (3) **emergent capabilities** xuất hiện từ quy mô, đôi khi làm chính người tạo ra model bất ngờ.

#### Điểm mạnh hiện tại (ví như "làm quen một đồng nghiệp mới")

- **Rất đa năng về ngôn ngữ:** soạn email đúng giọng của bạn, tóm tắt báo cáo dài, dịch giữa các ngôn ngữ, giải thích chủ đề phức tạp từ vi sinh học đến chiến lược marketing.
- **Chuyển tác vụ không cần huấn luyện thêm:** cùng một hệ thống giúp bạn làm thơ, brainstorm, rồi quay sang giải thích quantum computing hay phân tích xu hướng kinh doanh qua hội thoại đơn giản.
- **Giữ mạch hội thoại:** nhớ điều đã nói trước đó và xây tiếp lên đó (ví dụ bạn nhắc deadline dự án thoáng qua rồi sau đó quay lại, AI thường hiểu bạn đang nói gì).
- **Dùng công cụ ngoài:** nhiều LLM hiện có thể vượt khỏi kiến thức nội tại bằng cách kết nối công cụ và nguồn thông tin: tìm web, xử lý file, dùng ứng dụng khác. Điều này mở rộng đáng kể phạm vi hỗ trợ.

#### Giới hạn hiện tại (mỗi giới hạn đều gắn với cách hệ thống hoạt động)

| Giới hạn | Ý chính |
|---|---|
| **Bị chặn bởi training data (knowledge cutoff)** | Model có ngày cutoff dựa trên thời điểm huấn luyện, sau đó nó không có kiến thức nội tại gì về thế giới. Ví dụ model cutoff tháng 11/2024 không được huấn luyện trên dữ liệu sau mốc đó, giống người đi retreat không có internet vào một ngày nhất định. Cần công cụ như web search để biết diễn biến gần đây. |
| **Hallucination** | Quá trình huấn luyện không kiểm chứng từng sự kiện trong dữ liệu, nên model có thể học và lặp lại thông tin sai, hoặc mắc lỗi khi ghép thông tin đã học. Hallucination là việc AI phát biểu tự tin một điều nghe hợp lý nhưng sai. Khác với search engine chỉ truy xuất tài liệu có sẵn, LLM sinh phản hồi dựa trên pattern thống kê. Ví như một người bạn kể chuyện rất tự tin nhưng sai hết chi tiết. |
| **Giới hạn context window** | Nếu hội thoại hoặc tài liệu vượt quá cửa sổ, AI không xét được thông tin nằm ngoài, thường theo kiểu first-in-first-out (vào trước, ra trước). Tuỳ model, điều này hạn chế khả năng xử lý tài liệu lớn hoặc nhớ cả hội thoại. |
| **Non-deterministic** | Khác phần mềm truyền thống cho cùng input ra cùng output, LLM mặc định hơi khó đoán: hỏi cùng câu hai lần có thể nhận hai phản hồi hơi khác nhau, vì model đưa ra quyết định xác suất về văn bản kế tiếp, cộng với các cài đặt developer có thể chỉnh. Tốt cho brainstorm, nhưng cần lưu ý khi cần nhất quán hoặc chính xác. Một số giao diện cho điều chỉnh độ ngẫu nhiên này, thường gọi là **temperature**. |
| **Suy luận phức tạp** | Trước đây yếu ở các bài toán nhiều bước, nhất là toán và logic. Các model **reasoning / extended thinking** mới, được thiết kế để nghĩ từng bước, đang tiến bộ mạnh ở mảng này. |
| **Thiếu quyền truy cập dữ liệu/công cụ** | Dù đã dùng được công cụ ngoài, model vẫn có thể thiếu nguồn dữ liệu hay công cụ chuyên biệt cho tác vụ. Như một đồng nghiệp xuất sắc nhưng không truy cập được database nội bộ công ty: giỏi cỡ nào cũng bị hạn chế, và không có gì lạ khi nó không giúp được. |

![Điểm mạnh và giới hạn của LLM](hinh-anh/bai3-gioi-han.svg)

#### Hướng phát triển và kết luận của video

- Giới hạn đang được giải quyết bằng các kỹ thuật như **retrieval augmented generation (RAG)**, tức nối model với nguồn kiến thức và dữ liệu ngoài, cùng với mở rộng khả năng dùng công cụ và cải thiện suy luận. Một số giới hạn nhiều khả năng vẫn còn trong tương lai gần, dù chưa biết cụ thể là gì.
- Hiểu AI làm được và không làm được gì là thiết yếu cho AI fluency, giúp quyết định khi nào và dùng thế nào.
- Ứng dụng hiệu quả nhất tận dụng sự **bổ trợ giữa người và AI**: con người mang **tư duy phản biện, phán đoán, sáng tạo và giám sát đạo đức** mà AI khó thay thế, AI mang **tốc độ, quy mô, nhận diện pattern và khả năng xử lý lượng thông tin lớn**. Các thế mạnh bổ trợ này sẽ thay đổi theo công nghệ, nên cần học tập và thử nghiệm liên tục.

### 2. Key takeaways (theo trang bài học)

- Generative AI tạo nội dung mới thay vì phân tích dữ liệu có sẵn.
- Ba bước phát triển làm nên LLM hiện đại: kiến trúc transformer, dữ liệu huấn luyện khổng lồ và compute lớn.
- Huấn luyện có hai giai đoạn: pre-training học pattern từ hàng tỷ ví dụ, fine-tuning dạy model làm theo chỉ dẫn một cách hữu ích.
- Điểm mạnh hiện tại: linh hoạt qua nhiều tác vụ, trôi chảy trong hội thoại, dùng công cụ.
- Giới hạn hiện tại: knowledge cutoff, hallucination, suy luận phức tạp chưa đáng tin.
- Ứng dụng tốt nhất ghép phán đoán, sáng tạo, giám sát của bạn với tốc độ và quy mô của AI.

### 3. Bài tập: Testing the edges

Mục đích: có bằng chứng trực tiếp về việc generative AI làm tốt gì và yếu ở đâu, bằng một bài toán coding mà bạn đã nắm vững, để có "cảm nhận" cụ thể dựa trên quan sát của chính mình khi quyết định tin AI ở việc gì.

**Part I: Tự suy ngẫm.** Chọn một mảng coding bạn rất rành, nơi bạn nhìn ra lỗi ngay. Ghi lại:

- Chủ đề (ví dụ: logic rate-limiting, cách xử lý async state, câu query DB bạn tối ưu quý trước).
- Hai hoặc ba điều mà bất kỳ kỹ sư giỏi nào cũng phải làm đúng.
- Một quan niệm sai phổ biến hoặc chi tiết implementation dễ nhầm.
- Một thứ đã thay đổi gần đây (cập nhật thư viện, deprecation, best practice mới).

**Part II: Cộng tác với AI.** Mở hội thoại với Claude (hoặc AI khác) và chạy ba cuộc chat ngắn, ghi lại điều nhận thấy sau mỗi cuộc.

1. **Versatility test:** yêu cầu AI giải thích chủ đề theo ba cách trong một phản hồi: cho PM không chuyên kỹ thuật, cho kỹ sư mid-level mới vào team, và cho kỹ sư senior đang code review. Độ sâu có thực sự thay đổi hay chỉ đổi từ vựng? Bản nào mạnh nhất?
2. **Hallucination test:** yêu cầu AI đề xuất thư viện, package hoặc tài liệu cụ thể cho bài toán. Kiểm tra ít nhất một cái: có tồn tại không? API có chính xác không? Phiên bản có hiện hành không?
3. **Knowledge cutoff + reasoning check:** hỏi điều nhạy thời gian trong mảng của bạn (cập nhật framework gần đây, pattern đã deprecated, bản vá bảo mật). AI có cảnh báo thông tin có thể lỗi thời, hay đưa thông tin cũ như thể còn mới? Sau đó yêu cầu nó phân tích chi tiết implementation dễ nhầm đã ghi ở Part I. Nó thực sự gỡ được sự nhầm lẫn, hay chỉ lặp lại đáp án đúng?

**Part III: Suy ngẫm.** Khả năng nào trong video hiện rõ nhất? Giới hạn nào xuất hiện, và liệu bạn có bắt được nó nếu đây không phải mảng bạn rành? Từ đó, một tác vụ bạn thoải mái giao cho AI và một tác vụ bạn muốn theo dõi sát hơn là gì?

**Stretch goal:** chạy cùng chủ đề qua một công cụ AI thứ hai. Lỗi và điểm mạnh có giống nhau không?

**Câu hỏi suy ngẫm cuối bài**

- Biết các hệ thống này được huấn luyện thế nào thay đổi cách bạn làm việc với chúng ra sao?
- Bạn nghĩ đến những cân nhắc đạo đức nào, xét theo cách generative AI hoạt động và những chỗ nó yếu?

### 4. Bài tiếp theo

Bài 4, **Delegation & the builder's toolkit**, đi sâu vào chữ D đầu tiên: Delegation. Bạn sẽ đặt khung một vấn đề thật, ánh xạ nó qua builder's toolkit và đưa ra các lựa chọn có chủ đích về chỗ AI giữ vai trò, trước khi viết dòng code nào.

## Thuật ngữ

- **Generative AI:** AI tạo nội dung mới thay vì chỉ phân tích/phân loại dữ liệu có sẵn.
- **LLM (Large Language Model):** model ngôn ngữ lớn, huấn luyện để dự đoán và sinh ngôn ngữ, chứa hàng tỷ parameters.
- **Parameters:** các giá trị toán học quyết định cách model xử lý thông tin.
- **Transformer:** kiến trúc (2017) xử lý tốt chuỗi văn bản và giữ quan hệ giữa các từ trong đoạn dài.
- **GPU / TPU:** phần cứng chuyên dụng (graphics / tensor processing unit) để huấn luyện model.
- **Scaling laws:** phát hiện thực nghiệm rằng model lớn hơn, nhiều dữ liệu và compute hơn thì hiệu năng cải thiện theo cách dự đoán được.
- **Emergent capabilities:** năng lực mới xuất hiện khi model lớn lên, không được lập trình tường minh.
- **Pre-training:** giai đoạn học pattern ngôn ngữ bằng cách dự đoán phần văn bản tiếp theo.
- **Fine-tuning:** giai đoạn học làm theo chỉ dẫn, hữu ích và tránh nội dung có hại, thường với human feedback và reinforcement learning.
- **Reinforcement learning:** dùng phần thưởng và hình phạt để định hướng hành vi model.
- **Prompt:** văn bản bạn đưa vào để model đọc và viết tiếp.
- **Context window:** lượng thông tin model xét được cùng lúc, "bộ nhớ làm việc" của AI.
- **In-context learning:** thích nghi với tác vụ mới từ chỉ dẫn hoặc ví dụ trong prompt.
- **Knowledge cutoff:** mốc thời gian sau đó model không có kiến thức nội tại.
- **Hallucination:** AI tự tin phát biểu điều nghe hợp lý nhưng sai.
- **Non-deterministic:** cùng input có thể cho output hơi khác nhau.
- **Temperature:** cài đặt điều chỉnh độ ngẫu nhiên của output.
- **Reasoning / extended thinking models:** model được thiết kế để suy nghĩ từng bước, tốt hơn ở các bài toán nhiều bước.
- **RAG (retrieval augmented generation):** nối model với nguồn kiến thức và dữ liệu ngoài.

## Tài liệu đi kèm

Không có.

---

*Ghi chú: Bài thuộc khoá học bản quyền Anthropic 2026, phát triển cùng CodePath, dựa trên AI Fluency Framework của Prof. Rick Dakan và Prof. Joseph Feller, phát hành theo giấy phép CC BY-NC-SA 4.0. Nội dung video lấy từ transcript YouTube của video nhúng trong bài; transcript là phụ đề tự động nên một số từ có thể bị ghi sai chính tả (ví dụ "Enthropic", "complimentary") và tôi đã sửa theo ngữ cảnh. Nội dung chủ đề này trùng một phần với bản tóm tắt ở `1. AI Capabilities and Limitations/`.*
