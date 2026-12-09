# Hướng dẫn gọi Claude API từ đầu (step by step)

Hướng dẫn này đi từ lúc chưa có gì (chưa có tài khoản, chưa có API key, chưa cài Python) cho đến khi chạy được một đoạn code gửi message lên **Claude Platform** và nhận câu trả lời của Claude.

- **Nguồn:** tài liệu chính thức bắt đầu từ trang [API overview](https://platform.claude.com/docs/en/api/overview) và các trang liên quan (danh sách ở cuối bài), cộng với giao diện thật của Claude Console.
- **Thời điểm:** tháng 12/2026. Giá, tên model và giao diện có thể thay đổi; khi có khác biệt, lấy tài liệu chính thức làm chuẩn.
- **Máy dùng trong ví dụ:** Windows 10/11 với PowerShell. Lệnh cho macOS/Linux được ghi kèm ở những chỗ khác nhau.
- **Ảnh chụp màn hình:** chụp trên một organization mới, chưa nạp tiền. Tên người dùng và tên organization đã được thay bằng tên mẫu "An", phần địa chỉ thanh toán đã làm mờ.

---

## Mục lục

0. [Tổng quan](#0-tổng-quan)
1. [Chuẩn bị](#bước-1-chuẩn-bị)
2. [Tạo tài khoản Claude Console](#bước-2-tạo-tài-khoản-claude-console)
3. [Thanh toán: nạp credit](#bước-3-thanh-toán-nạp-credit)
4. [Tạo API key](#bước-4-tạo-api-key)
5. [Lưu API key vào biến môi trường](#bước-5-lưu-api-key-vào-biến-môi-trường)
6. [Cài Python](#bước-6-cài-python)
7. [Tạo project và cài Claude SDK](#bước-7-tạo-project-và-cài-claude-sdk)
8. [Viết code và gọi Claude](#bước-8-viết-code-và-gọi-claude)
9. [(Tuỳ chọn) Gọi bằng cURL không cần Python](#bước-9-tuỳ-chọn-gọi-bằng-curl-không-cần-python)
10. [Kiểm tra chi phí](#bước-10-kiểm-tra-chi-phí)
11. [Lỗi thường gặp](#bước-11-lỗi-thường-gặp)
12. [(Tuỳ chọn) Đăng nhập bằng ant CLI thay cho API key](#bước-12-tuỳ-chọn-đăng-nhập-bằng-ant-cli-thay-cho-api-key)
13. [Bước tiếp theo và tài liệu tham khảo](#bước-tiếp-theo-và-tài-liệu-tham-khảo)

---

## 0. Tổng quan

**Claude API** là một RESTful API đặt tại `https://api.anthropic.com`. Code của bạn gửi HTTP request lên đó để dùng các Claude model. Endpoint dùng trong hướng dẫn này là **Messages API** (`POST /v1/messages`): gửi một hoặc nhiều message, nhận lại câu trả lời.

![Lộ trình 6 bước từ con số 0 đến lần gọi API đầu tiên](hinh-anh/so-do-tong-quan.svg)

*Hình 0.1: Ba bước đầu làm trên Claude Console (trình duyệt), ba bước sau làm trên máy tính của bạn.*

Bạn cần đúng ba thứ:

| Thứ cần có | Lấy ở đâu | Bước |
|---|---|---|
| Tài khoản **Claude Console** (kèm một **organization**) | https://platform.claude.com | 2 |
| **Credit** trong organization (tiền trả trước) | Console › Spending & usage › **Billing** | 3 |
| Cách xác thực: **Developer API key** | Console › Keys › **API keys** | 4 |

> **Chi phí:** Claude API **không có free tier**, không có bản dùng thử tự phục vụ, tài khoản mới **không được tặng credit**. Phải nạp ít nhất **$5 USD** (cộng thuế) trước khi gọi được API, trừ khi bạn đang trả tiền gói Claude Max, Ultra hoặc Team (xem [3.6](#36-cách-không-cần-thẻ-credit-kèm-gói-max-ultra-team)). Bù lại, một lần gọi thử chỉ tốn chưa tới 1 cent.

> **Phân biệt:** **Claude Console** (platform.claude.com) dành cho developer, tính tiền theo lượng token dùng qua API. Nó khác với ứng dụng chat **claude.ai** (gói Free/Pro/Max...). Đăng ký gói Pro trên claude.ai **không** cho bạn credit để gọi API.

---

## Bước 1: Chuẩn bị

1. **Quốc gia được hỗ trợ.** Claude API chỉ dùng được ở các quốc gia và vùng lãnh thổ trong danh sách [Supported regions](https://www.anthropic.com/legal/supported-regions). **Việt Nam có trong danh sách** (kiểm tra tháng 12/2026). Danh sách tính theo nơi bạn đang ở thực tế khi dùng.
2. **Email hoặc tài khoản Google** để đăng ký.
3. **Phương thức thanh toán quốc tế:** thẻ Visa/Mastercard thanh toán được trực tuyến bằng USD, hoặc Apple Pay / Google Pay (hộp thoại nạp tiền có cả ba lựa chọn).
4. **Một trình soạn code.** Notepad có sẵn trong Windows là đủ; nếu muốn tiện hơn thì cài [Visual Studio Code](https://code.visualstudio.com/) (miễn phí).
5. **Python**: hướng dẫn cài đặt chi tiết ở [Bước 6](#bước-6-cài-python), chưa cần cài lúc này.

**Mở PowerShell trên Windows:** bấm phím **Windows**, gõ `PowerShell`, chọn **Windows PowerShell**. Hoặc chuột phải nút Start, chọn **Terminal**. Mọi lệnh trong hướng dẫn được gõ vào cửa sổ này rồi bấm **Enter**.

---

## Bước 2: Tạo tài khoản Claude Console

1. Mở trình duyệt, vào **https://platform.claude.com**.
2. Đăng ký (sign up) bằng email hoặc tài khoản Google, làm theo hướng dẫn xác minh email.
3. Lần đầu đăng nhập, Console hỏi thêm một số thông tin về bạn và **organization** (tên, mục đích sử dụng). Dùng cá nhân thì cứ đặt theo tên mình; Console tự đặt tên organization cá nhân dạng "*Tên*'s Individual Org".

   > **[Chưa có ảnh]** Trang đăng ký và màn hình điền thông tin lần đầu: cần chụp bằng một tài khoản chưa đăng ký, trong tab ẩn danh.

4. Đăng nhập xong, bạn vào trang **Dashboard**:

   ![Dashboard của Claude Console với organization mới](hinh-anh/01-console-dashboard.jpg)

   *Hình 2.1: Dashboard của một organization mới. **Organization credits** đang là $0.00. Hai nút hay dùng là **Add funds** (nạp tiền) ở góc trên bên phải và **Get API key**. Menu bên trái chia hai nhóm **Build** và **Organization**.*

Menu bên trái gồm:

| Nhóm | Mục | Bên trong có |
|---|---|---|
| Build | **Messages** | Overview, **Playground** (thử Claude trên trình duyệt), Batches, Logs |
| Build | Agents, Resources | Dành cho Claude Managed Agents, chưa cần |
| Organization | **Keys** | **API keys**, Service accounts, Workload identity, App integrations, Linked platforms |
| Organization | **Spending & usage** | Overview, **Cost**, **Billing**, **API usage**, **Rate limits**, Caching analytics, Claude Code usage |
| Organization | Customers, Settings | Thiết lập organization, thành viên, workspace |

**Khái niệm cần biết:**

- **Organization**: đơn vị chứa mọi thứ (thành viên, credit, API key, giới hạn chi tiêu). Credit và hóa đơn gắn với organization, không gắn với cá nhân.
- **Workspace**: nhóm nhỏ trong organization để tách dự án. Có sẵn **Default workspace**, người mới chỉ cần dùng cái này.
- **Role**: muốn nạp tiền cần role **Admin** hoặc **Billing**. Người tự tạo organization là admin.

---

## Bước 3: Thanh toán: nạp credit

### 3.1. Claude API tính tiền như thế nào?

![Sơ đồ dòng tiền: Buy credits, Credit balance, trừ tiền mỗi request, auto-reload](hinh-anh/so-do-thanh-toan.svg)

*Hình 3.1: Cơ chế credit trả trước.*

- **Trả trước (prepaid usage credits):** nạp tiền vào số dư của organization, mỗi request trừ dần theo bảng giá. Credit mua dùng chung cho Claude API, Playground và Claude Code (khi đăng nhập bằng tài khoản Console).
- **Tính theo token:** token là một mẩu văn bản (khoảng vài ký tự). Giá ghi theo **$/MTok** (USD trên 1 triệu token), tính riêng **input** (bạn gửi lên) và **output** (Claude trả về).
- **Chỉ tính request thành công.** Request lỗi không bị tính. Riêng request bị phía bạn ngắt giữa chừng (timeout, mất mạng) trong khi server vẫn xử lý thành công thì **vẫn bị tính**.
- **Hết credit là dừng:** API và Playground không chạy nữa cho đến khi nạp thêm. Không có chuyện "nợ" rồi bị trừ thẻ sau, trừ khi bạn bật auto-reload.
- Mọi khoản thanh toán bằng **USD**.

Giá một số model chính (trang [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), tháng 12/2026):

| Model | Model ID | Input | Output | Phù hợp |
|---|---|---|---|---|
| Claude Fable 5.2 | `claude-fable-5-2` | $8 / MTok | $40 / MTok | Suy luận khó, agentic dài hơi |
| Claude Opus 5.5 | `claude-opus-5-5` | $4 / MTok | $20 / MTok | Agentic coding, công việc tri thức dài |
| Claude Sonnet 5.5 | `claude-sonnet-5-5` | $2 / MTok | $10 / MTok | Cân bằng tốc độ và trí tuệ |
| Claude Haiku 5.5 | `claude-haiku-5-5` | $0.10 / MTok (prompt ≤ 100k token) | $0.50 / MTok | Khối lượng lớn, cần nhanh |

**Ước tính cho lần gọi thử** (khoảng 30 token input, khoảng 300 token output):

- Opus 5.5: 30 × $4 / 1.000.000 + 300 × $20 / 1.000.000 ≈ **$0,006**.
- Haiku 5.5: ≈ **$0,00015**.

Nạp $5 là quá đủ để học và thử nghiệm.

### 3.2. Organization mới: "Evaluation access" nhưng vẫn phải nạp tiền

Organization mới được xếp vào **Evaluation tier**: trang API keys hiện khung **Evaluation access** kèm nút **Set up billing**, và trang Rate limits ghi nhãn **Evaluation tier** với giới hạn thấp hơn mức tiêu chuẩn. Dù vậy, **khi số dư là $0 thì vẫn không gọi được Claude**: Playground báo ngay "You are out of credits":

![Playground báo hết credit](hinh-anh/06-playground-het-credit.jpg)

*Hình 3.2: Playground (Build › Messages › Playground) của organization chưa nạp tiền: khung bên phải báo **You are out of credits** kèm nút **Buy credits**.*

### 3.3. Nạp credit lần đầu (Buy credits)

1. Vào **Spending & usage › Billing** (https://platform.claude.com/spending/billing). Cũng có thể bấm **Add funds** ở góc trên bên phải bất kỳ trang nào.

   ![Trang Billing khi chưa nạp tiền](hinh-anh/02-billing-chua-nap.jpg)

   *Hình 3.3: Trang Billing khi chưa có credit: "Buy credits to get started", nút **Buy credits from $5**, ghi chú credit hết hạn sau 1 năm.*

2. Bấm **Buy credits from $5**. Hộp thoại **Buy credits to get started** mở ra.
3. **Chọn số tiền:** $5 (*Starting out*), $20 (*Recommended*, được chọn sẵn), $100 (*Building*) hoặc **Other** (tự nhập, tối thiểu $5). Lần đầu nên **chọn lại $5**.
4. **Chọn phương thức thanh toán:** **Card**, **Apple Pay** hoặc **Google Pay**.

   ![Hộp thoại Buy credits: chọn số tiền và phương thức thanh toán](hinh-anh/03-buy-credits-1-so-tien.jpg)

   *Hình 3.4: Phần đầu hộp thoại: bốn mức tiền, ba phương thức thanh toán, rồi tới **Billing address**. Phần địa chỉ trong ảnh đã làm mờ.*

5. **Billing address:** điền họ tên, quốc gia (*Country or region*), địa chỉ. Ô *My shipping address is the same as my billing address* để nguyên nếu địa chỉ giao hàng trùng. Thông tin này dùng để **tính thuế**.
6. **Credit card:** mở mục này và nhập số thẻ, ngày hết hạn, mã CVC (nếu chọn Card).
7. **Business tax ID** (không bắt buộc): chỉ điền nếu bạn là doanh nghiệp có đăng ký thuế. Với địa chỉ ở Việt Nam, ô này ghi *Vietnamese tax ID number*. Cá nhân thì bỏ trống.
8. **Auto-reload: kiểm tra kỹ.** Trong hộp thoại, công tắc **Auto-reload đang bật sẵn**, với *When balance reaches* = **$10** và *Top up to* = **$50**. Nghĩa là mỗi khi số dư còn $10, thẻ sẽ **tự bị trừ** để nạp lên $50. Người mới học nên **tắt công tắc này** (chi tiết ở [3.4](#34-auto-reload-tự-động-nạp)).

   ![Hộp thoại Buy credits: Business tax ID và Auto-reload](hinh-anh/04-buy-credits-2-auto-reload.jpg)

   *Hình 3.5: Phần giữa hộp thoại: Credit card, Business tax ID và Auto-reload đang bật sẵn ($10 → $50).*

9. **Xem tổng tiền:** khung cuối hiện *Usage credits* (tiền credit), *Estimated tax* (thuế ước tính) và *Total due* (tổng phải trả). Ví dụ trong ảnh: mua $20 với địa chỉ thanh toán ở Việt Nam thì thuế ước tính $2,22, tổng $22,22.
10. Bấm nút **Buy $… of credits**. Bấm nút này là đồng ý **Credit Terms** của Anthropic.

    ![Hộp thoại Buy credits: tổng tiền và nút mua](hinh-anh/05-buy-credits-3-tong-tien.jpg)

    *Hình 3.6: Phần cuối hộp thoại: Usage credits + Estimated tax = Total due, nút **Buy $20 of credits**. Nhớ chọn lại $5 nếu chỉ muốn thử.*

11. Credit có hiệu lực **ngay**. Số dư hiện trên trang Billing, trên Dashboard (*Organization credits*) và ở góc trên bên phải Console.

**Điều khoản cần biết trước khi bấm mua:**

- Credit **hết hạn sau 1 năm** kể từ ngày mua, không gia hạn được. Credit hết hạn hiện trong **Invoice history** trên trang Billing.
- **Mọi khoản nạp credit đều không hoàn tiền (non-refundable).**
- Thuế cộng thêm tùy theo địa chỉ thanh toán.

### 3.4. Auto-reload (tự động nạp)

Auto-reload tự mua thêm credit khi số dư xuống dưới ngưỡng bạn đặt, giúp ứng dụng chạy thật không bị dừng giữa chừng vì hết tiền. Đổi lại, thẻ bị trừ tiền tự động.

Sau khi đã có credit, quản lý auto-reload trên trang **Billing**:

1. Ở mục **Credit balance**, bấm **Set up auto-reload** (nếu đã bật thì nút ghi **Manage auto-reload**).
2. **When credit balance reaches**: số dư sẽ kích hoạt việc nạp.
3. **Bring credit balance back up to**: số dư muốn nạp lên tới.
4. Bấm **Turn on** (hoặc **Update** nếu đang sửa).

> **Cẩn thận:** nếu số dư hiện tại đã thấp hơn hoặc bằng ngưỡng vừa đặt, nút sẽ ghi **Turn on and purchase** hoặc **Update and purchase**, và thẻ bị trừ **ngay lập tức** để đưa số dư lên mức mục tiêu (cộng thuế).

**Tắt auto-reload:** **Manage auto-reload** → **Turn off** → bấm **Turn off** lần nữa để xác nhận.

### 3.5. Đổi phương thức thanh toán

Trang **Billing** → bấm **biểu tượng bút chì** cạnh phương thức thanh toán hiện tại → nhập thẻ mới trong hộp thoại **Update payment method** → **Update**.

### 3.6. Cách không cần thẻ: credit kèm gói Max, Ultra, Team

Nếu bạn đang trả tiền gói **Claude Max, Ultra hoặc Team** trên claude.ai, gói đó có kèm credit API hằng tháng và **không cần thêm phương thức thanh toán** trong Console:

| Gói | Credit API mỗi tháng |
|---|---|
| Max | $100 USD |
| Ultra | $200 USD |
| Team | $20/Standard seat, $100/Premium seat, gộp chung, tối đa $500 USD |

Gói **Free, Pro và Enterprise không được hưởng**. Phải dùng gói đủ điều kiện ít nhất **7 ngày** mới nhận được.

Cách nhận:

1. Trên **claude.ai** (bằng trình duyệt web), vào **Settings > Billing** (Max/Ultra) hoặc **Organization settings > Billing** (Team).
2. Ở mục **API credits**, chọn organization trong Console sẽ nhận credit rồi bấm liên kết (đồng ý điều khoản chương trình).
3. Credit hiện ở mục **Promotional credits** trên trang Billing của Console.

Lưu ý:

- Mỗi gói chỉ liên kết với **một** organization và **không tự đổi được** (muốn đổi phải liên hệ support), nên hãy chọn đúng organization sẽ dùng.
- Credit này dùng cho Claude API, Claude Managed Agents, Claude Agent SDK và Playground; **không** dùng cho Claude Code hay extra usage trong ứng dụng Claude.
- Credit **hết hạn cuối mỗi chu kỳ thanh toán, không cộng dồn**. Credit kèm gói được trừ trước, sau đó mới tới credit tự mua.

### 3.7. Giới hạn chi tiêu: usage tier và spend limit

Có hai lớp chặn chi tiêu theo tháng:

**a) Trần của usage tier (do Anthropic đặt).** Organization được tự động xếp bậc theo lịch sử sử dụng:

| Usage tier | Monthly spend cap |
|---|---|
| Evaluation | Bậc khởi đầu của organization mới, giới hạn thấp hơn mức tiêu chuẩn, tự tăng dần khi có lịch sử sử dụng |
| Start | $500 USD |
| Build | $1.000 USD |
| Scale | $200.000 USD |
| Custom | Không giới hạn, thỏa thuận riêng với Anthropic |

Xem bậc và giới hạn hiện tại ở **Spending & usage › Rate limits**:

![Trang Rate limits, Evaluation tier](hinh-anh/07-rate-limits-evaluation-tier.jpg)

*Hình 3.7: Trang Rate limits của organization mới, nhãn **Evaluation tier**. Mỗi model có giới hạn riêng: input token, output token và số request.*

Chạm trần của tier thì API trả về lỗi **429** và dừng tới **00:00 UTC ngày 1 tháng sau**, trừ khi được nâng bậc sớm hơn (nút **Request tier increase** trên trang Rate limits).

**b) Spend limit (do bạn tự đặt, thấp hơn trần).** Đây là cách an toàn nhất để không tiêu quá tay:

1. Vào **Spend limits**: https://platform.claude.com/spending/spend-limits.
2. Cạnh **Monthly spend limit** của organization, bấm **Adjust limit** hoặc **Set limit**.
3. Nhập số tiền (không vượt trần của tier) rồi lưu.

Chạm spend limit tự đặt thì request trả về lỗi **400** `invalid_request_error`, thông báo bắt đầu bằng `You have reached your specified API usage limits`.

> Khi organization **chưa nạp tiền**, mở đường dẫn Spend limits sẽ bị chuyển về trang Billing (ghi nhận tháng 12/2026). Hãy đặt spend limit **ngay sau khi nạp tiền lần đầu**.

---

## Bước 4: Tạo API key

**Developer API key** là chuỗi bí mật cho phép code gọi Claude. (Loại **Admin API key** dùng để quản trị organization và không gọi được Claude; không phải loại cần tạo ở đây.)

1. Vào **Keys › API keys** (https://platform.claude.com/keys/api-keys), hoặc bấm **Get API key** trên Dashboard.

   ![Trang API keys chưa có key nào](hinh-anh/08-api-keys.jpg)

   *Hình 4.1: Trang API keys của organization mới: chưa có key (số 0 cạnh tiêu đề), khung **Evaluation access** với nút **Set up billing**, nút **Create key** ở góc phải và ở giữa trang.*

2. Bấm **Create key**. Hộp thoại đầu tiên giới thiệu **identity federation** (một cách xác thực không cần key, dành cho môi trường cloud/CI). Trên máy cá nhân, bấm **Continue with an API key**.

   ![Hộp thoại giới thiệu identity federation](hinh-anh/09-create-key-chon-cach.jpg)

   *Hình 4.2: Chọn **Continue with an API key** (dòng chữ phía dưới), không chọn *Set up identity federation*.*

3. Điền form **Create API key**:
   - **Name**: tên gợi nhớ, ví dụ `hoc-claude-api`.
   - **Expires**: thời hạn của key, **không đổi được sau khi tạo**. Các lựa chọn: 3 hours, 1 day, 7 days, **30 days** (mặc định), Custom, **Never** (tô đỏ vì rủi ro: key không bao giờ hết hạn). Để học thì để 30 ngày hoặc ngắn hơn.
   - **Linked account**: để mặc định là **tên của bạn**. Dòng giải thích: request dùng key này hành động với tư cách của bạn; key bị vô hiệu nếu bạn rời organization.
   - **Scope**: để **Default workspace**. Key chỉ dùng được trong workspace đó và không dùng được Admin API. (Nếu chọn phạm vi **Organization**, mỗi request phải gửi thêm header `anthropic-workspace-id`, người mới chưa cần.)

   ![Form Create API key](hinh-anh/10-create-key-form.jpg)

   *Hình 4.3: Form Create API key với các giá trị mặc định: Expires 30 days, Linked account là bạn, Scope là Default workspace.*

   ![Các lựa chọn thời hạn của key](hinh-anh/11-create-key-expires.jpg)

   *Hình 4.4: Danh sách **Expires**. **Never** được tô đỏ để cảnh báo.*

4. Bấm **Create key**.
5. **Copy key ngay và cất ở nơi an toàn.** Console **chỉ hiện đầy đủ key một lần duy nhất**. Mất key thì không xem lại được, chỉ có thể tạo key mới. Key có dạng `sk-ant-api03-...`.

   > **[Chưa có ảnh]** Màn hình hiện key vừa tạo: nếu chụp thì phải che toàn bộ key, hoặc xóa key đó ngay sau khi chụp.

Không thấy nút **Create key** hoặc nút bị mờ: role của bạn không được tạo key, hoặc admin đã tắt việc tạo key. Hỏi admin của organization.

**Quy tắc an toàn cho API key:**

- Không dán key thẳng vào code, không commit lên Git, không gửi qua chat/email.
- Lưu trong biến môi trường (Bước 5) hoặc trình quản lý bí mật (secrets manager).
- Nghi bị lộ thì vào trang API keys xóa key đó và tạo key mới ngay: ai có key là tiêu được credit của bạn.

---

## Bước 5: Lưu API key vào biến môi trường

SDK và CLI chính thức tự đọc biến môi trường **`ANTHROPIC_API_KEY`**, nên code không cần chứa key.

### Windows (PowerShell)

**Lưu vĩnh viễn** cho user hiện tại (dán key thật vào giữa hai dấu nháy):

```powershell
setx ANTHROPIC_API_KEY "sk-ant-api03-..."
```

`setx` chỉ có tác dụng với **cửa sổ mở sau đó**. **Đóng PowerShell, mở cửa sổ mới** (nếu dùng VS Code thì tắt hẳn VS Code rồi mở lại), sau đó kiểm tra:

```powershell
$env:ANTHROPIC_API_KEY.Substring(0, 12)
```

![Đặt biến môi trường bằng setx và kiểm tra](hinh-anh/term-02-dat-bien-moi-truong.svg)

*Hình 5.1: `setx` báo `SUCCESS`. Trong cửa sổ mới, lệnh kiểm tra in 12 ký tự đầu `sk-ant-api03` (không in cả key ra màn hình).*

**Chỉ đặt tạm** cho cửa sổ hiện tại (đóng cửa sổ là mất):

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-api03-..."
```

### macOS / Linux

```bash
# Tạm thời, cho phiên shell hiện tại
export ANTHROPIC_API_KEY="sk-ant-api03-..."

# Vĩnh viễn (zsh; nếu dùng bash thì thay ~/.zshrc bằng ~/.bashrc)
echo 'export ANTHROPIC_API_KEY=sk-ant-api03-...' >> ~/.zshrc
source ~/.zshrc
```

---

## Bước 6: Cài Python

Claude có SDK chính thức cho Python, TypeScript, C#, Go, Java, PHP và Ruby. Hướng dẫn này dùng **Python** vì dễ bắt đầu nhất.

### 6.1. Kiểm tra máy đã có Python chưa

Mở PowerShell, gõ:

```powershell
python --version
```

- Hiện `Python 3.x.y` (ví dụ `Python 3.12.10`): máy đã có Python, **bỏ qua phần 6.2**.
- Báo lỗi *not recognized*, hoặc mở ra **Microsoft Store**: máy chưa có Python, làm tiếp phần 6.2.

### 6.2. Cài Python trên Windows

Vào **https://www.python.org/downloads/**. Trang nhận biết bạn dùng Windows và hiện nút tải:

![Trang tải Python cho Windows trên python.org](hinh-anh/12-python-org-download.jpg)

*Hình 6.1: python.org (tháng 12/2026): nút vàng **Download Python install manager** là cách được khuyến nghị; dòng bên dưới *Or get the standalone installer for Python 3.15.3* là trình cài đặt truyền thống.*

Chọn **một** trong hai cách:

**Cách A: Python install manager (python.org khuyến nghị)**

1. Bấm **Download Python install manager** rồi mở file vừa tải (file `.msix`), bấm **Install**. Có thể cài cùng công cụ này từ **Microsoft Store** (tìm "Python install manager"); hai bản giống nhau.
2. Cài xong, **mở cửa sổ PowerShell mới** và gõ `python`. Nếu máy chưa có bản Python nào, install manager **tự cài bản ổn định mới nhất**.
3. Lần đầu cài một phiên bản Python, bạn có thể được hỏi có thêm thư mục `%LocalAppData%\Python\bin` vào **PATH** không. Nên đồng ý, để gọi được đủ các lệnh. Không đồng ý thì vẫn dùng được lệnh `py`.
4. Sau khi cài, máy có ba lệnh: `python`, `py` và `pymanager`.

**Cách B: Standalone installer (cách truyền thống)**

1. Bấm link **Python 3.15.3** ở dòng *Or get the standalone installer for...* để tải file `.exe`.
2. Mở file. Ở màn hình đầu tiên, **tích ô "Add python.exe to PATH"** ở dưới cùng. Đây là bước người mới hay quên nhất; quên thì lệnh `python` sẽ không chạy.
3. Bấm **Install Now**, chờ xong, bấm **Close**.

**Kiểm tra lại:** mở **cửa sổ PowerShell mới** (cửa sổ cũ chưa nhận PATH mới) và gõ:

```powershell
python --version
curl.exe --version
```

![Kiểm tra Python và curl trong PowerShell](hinh-anh/term-01-kiem-tra-cong-cu.svg)

*Hình 6.2: Kết quả thật trên một máy Windows 11. Số phiên bản trên máy bạn có thể khác; chỉ cần là Python 3. `curl.exe` có sẵn trong Windows 10/11, dùng ở Bước 9.*

**Gặp sự cố:**

- Gõ `python` lại mở **Microsoft Store**: Windows đang dùng "App execution alias" thay cho Python thật. Vào **Settings › Apps › Advanced app settings › App execution aliases**, tắt hai mục **python.exe** và **python3.exe**, rồi mở lại PowerShell.
- Báo *'python' is not recognized*: chưa mở cửa sổ mới sau khi cài, hoặc quên tích **Add python.exe to PATH** (cách B). Cách nhanh nhất là chạy lại installer, chọn **Modify** rồi bật tùy chọn thêm vào PATH, hoặc dùng lệnh `py` thay cho `python`.

### 6.3. Cài Python trên macOS / Linux

- **macOS:** tải bản macOS trên python.org (file `.pkg`, mở và bấm tiếp tục tới hết), hoặc dùng Homebrew: `brew install python`. Lệnh trên macOS là `python3`.
- **Ubuntu/Debian:** `sudo apt update && sudo apt install python3 python3-venv python3-pip`.
- Kiểm tra: `python3 --version`.

---

## Bước 7: Tạo project và cài Claude SDK

### 7.1. Tạo thư mục project

```powershell
mkdir claude-quickstart
cd claude-quickstart
```

### 7.2. Tạo môi trường ảo (virtual environment)

Môi trường ảo là một bản Python riêng cho project, giúp thư viện của project này không lẫn với project khác.

```powershell
python -m venv .venv
```

Lệnh này tạo thư mục `.venv` trong project. Tiếp theo **kích hoạt** môi trường ảo:

```powershell
.venv\Scripts\Activate.ps1
```

Kích hoạt thành công thì đầu dòng lệnh có thêm chữ **`(.venv)`**. Mỗi lần mở cửa sổ PowerShell mới để làm việc với project, phải `cd` vào thư mục project và kích hoạt lại.

Nếu lệnh kích hoạt báo lỗi *running scripts is disabled on this system* (Windows mặc định chặn chạy script PowerShell), có hai cách:

- **Không đổi thiết lập:** bỏ qua bước kích hoạt, gọi thẳng Python trong venv cho mọi lệnh: `.venv\Scripts\python.exe -m pip install anthropic` và `.venv\Scripts\python.exe quickstart.py`.
- **Cho phép chạy script cho riêng user của bạn** (đổi thiết lập bảo mật của PowerShell, tự cân nhắc): `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, rồi chạy lại lệnh kích hoạt.

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 7.3. Cài Claude SDK cho Python

```powershell
pip install anthropic
```

Kiểm tra SDK đã cài được:

```powershell
python -c "import anthropic; print(anthropic.__version__)"
```

![Tạo môi trường ảo và cài SDK anthropic](hinh-anh/term-03-venv-pip.svg)

*Hình 7.1: Kết quả thật: `pip` báo `Successfully installed ... anthropic-2.18.0 ...` và lệnh kiểm tra in ra `2.18.0` (phiên bản mới nhất tháng 12/2026). Dòng thông báo có pip bản mới (nếu có) không ảnh hưởng gì.*

---

## Bước 8: Viết code và gọi Claude

### 8.1. Tạo file code

Trong thư mục `claude-quickstart`, tạo file `quickstart.py`:

- Dùng Notepad: gõ `notepad quickstart.py` trong PowerShell, chọn **Yes** khi được hỏi tạo file mới.
- Dùng VS Code: gõ `code .` để mở cả thư mục, rồi tạo file mới tên `quickstart.py`.

Dán nội dung sau rồi **lưu** (Ctrl+S):

```python
import anthropic

# SDK tự đọc API key từ biến môi trường ANTHROPIC_API_KEY
client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-opus-5-5",   # đổi thành "claude-haiku-5-5" nếu muốn rẻ hơn
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "Xin chào Claude, hãy giới thiệu ngắn về bản thân bằng tiếng Việt.",
        }
    ],
)

# In phần chữ trong câu trả lời
for block in message.content:
    if block.type == "text":
        print(block.text)

# In số token đã dùng để theo dõi chi phí
print("---")
print("Input tokens :", message.usage.input_tokens)
print("Output tokens:", message.usage.output_tokens)
```

### 8.2. Hiểu đoạn code và request gửi đi

![Cấu trúc request và response của Messages API](hinh-anh/so-do-request-response.svg)

*Hình 8.1: Request gồm header (xác thực, phiên bản API, kiểu dữ liệu) và body JSON; response trả về câu trả lời và số token đã dùng.*

- `anthropic.Anthropic()` tạo **client**. Không truyền key vào code; SDK tự lấy từ `ANTHROPIC_API_KEY` và tự gửi các header `x-api-key`, `anthropic-version`, `content-type`.
- `client.messages.create(...)` gọi **Messages API** (`POST /v1/messages`) với ba tham số bắt buộc:
  - `model`: model ID muốn dùng.
  - `max_tokens`: số token output tối đa Claude được viết.
  - `messages`: danh sách message, mỗi message có `role` (`user` hoặc `assistant`) và `content`.
- Response (`message`) có:
  - `content`: danh sách **content block**; câu trả lời chữ nằm trong block `type == "text"`.
  - `stop_reason`: `end_turn` là Claude trả lời xong tự nhiên; `max_tokens` là bị cắt vì chạm giới hạn.
  - `usage`: số token input/output thật, là căn cứ tính tiền.

### 8.3. Chạy code

Đảm bảo đang ở thư mục `claude-quickstart` và đã kích hoạt `(.venv)`, rồi chạy:

```powershell
python quickstart.py
```

![Minh họa kết quả chạy quickstart.py](hinh-anh/term-04-ket-qua-quickstart.svg)

*Hình 8.2: **Ảnh minh họa**: Claude trả lời bằng tiếng Việt, sau đó là số token. Nội dung câu trả lời và số token mỗi lần mỗi khác.*

**Đến đây bạn đã gọi thành công Claude API từ code của mình.**

### 8.4. Mở rộng: system prompt và hội thoại nhiều lượt

Messages API là **stateless**: server không nhớ lượt trước, nên muốn hội thoại nhiều lượt thì gửi lại toàn bộ lịch sử trong `messages`, xen kẽ `user` và `assistant`. Tham số `system` đặt vai trò hoặc chỉ dẫn chung cho Claude:

```python
message = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    system="Bạn là trợ lý trả lời ngắn gọn bằng tiếng Việt.",
    messages=[
        {"role": "user", "content": "Thủ đô của Pháp là gì?"},
        {"role": "assistant", "content": "Paris."},
        {"role": "user", "content": "Dân số khoảng bao nhiêu?"},
    ],
)
print(message.content[0].text)
```

---

## Bước 9 (tuỳ chọn): Gọi bằng cURL không cần Python

Dùng khi muốn kiểm tra nhanh key và credit mà chưa cần cài Python, hoặc khi muốn nhìn rõ request HTTP thô. Request tới Messages API cần các header:

| Header | Giá trị | Ý nghĩa |
|---|---|---|
| `x-api-key` | API key của bạn | Xác thực (cũng có thể dùng `Authorization: Bearer <key>`) |
| `anthropic-version` | `2026-10-21` | Phiên bản API |
| `content-type` | `application/json` | Body là JSON |

### Trên Windows PowerShell

PowerShell xử lý dấu nháy trong JSON khác với bash, nên cách ổn định nhất là để body trong file riêng.

1. Trong thư mục `claude-quickstart`, tạo file `body.json` (`notepad body.json`) với nội dung:

   ```json
   {
     "model": "claude-opus-5-5",
     "max_tokens": 1000,
     "messages": [
       { "role": "user", "content": "Xin chào Claude, hãy giới thiệu ngắn về bản thân bằng tiếng Việt." }
     ]
   }
   ```

2. Gửi request. Phải gõ **`curl.exe`**, vì trong Windows PowerShell 5.1 chữ `curl` là tên gọi tắt của một lệnh khác (`Invoke-WebRequest`):

   ```powershell
   curl.exe https://api.anthropic.com/v1/messages `
     -H "content-type: application/json" `
     -H "x-api-key: $env:ANTHROPIC_API_KEY" `
     -H "anthropic-version: 2026-10-21" `
     --data-binary "@body.json"
   ```

   Dấu `` ` `` ở cuối dòng là ký tự xuống dòng của PowerShell. `--data-binary` gửi nguyên file, giữ đúng tiếng Việt có dấu (file phải lưu dạng UTF-8, Notepad bản mới mặc định như vậy).

### Trên macOS / Linux / Git Bash

```bash
curl https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 1000,
    "messages": [
      {"role": "user", "content": "Xin chào Claude, hãy giới thiệu ngắn về bản thân bằng tiếng Việt."}
    ]
  }'
```

Thành công thì API trả về JSON đúng cấu trúc ở Hình 8.1 (có `content`, `stop_reason`, `usage`).

---

## Bước 10: Kiểm tra chi phí

| Trang (Spending & usage) | Xem gì |
|---|---|
| **Billing** | Số dư credit còn lại, lịch sử hóa đơn |
| **Cost** | Chi phí theo ngày, lọc theo workspace, API key, model |
| **API usage** | Số token và request theo thời gian, biểu đồ so với rate limit |
| **Rate limits** | Bậc (tier) hiện tại và mức dùng so với giới hạn |

![Trang Cost](hinh-anh/13-cost.jpg)

*Hình 10.1: Trang Cost: tổng chi phí (Total cost) và chi phí theo loại (token, web search, code execution, session runtime), lọc theo Workspace / API key / Model. Dữ liệu mới có thể mất vài giờ mới hiện ("Recent usage can take a few hours to appear here").*

Sau vài lần gọi thử, số dư chỉ giảm vài cent hoặc ít hơn. Nếu thấy chi phí tăng bất thường, kiểm tra xem key có bị lộ không (Bước 4).

---

## Bước 11: Lỗi thường gặp

| Triệu chứng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| `TypeError: "Could not resolve authentication method..."` | Python không thấy `ANTHROPIC_API_KEY` (chưa đặt, hoặc dùng `setx` nhưng chưa mở cửa sổ mới) | Mở cửa sổ mới, kiểm tra bằng lệnh ở Bước 5 |
| `401` `authentication_error`, `invalid x-api-key` | Key sai, copy thiếu ký tự, key đã bị xóa hoặc hết hạn | Kiểm tra lại biến môi trường; tạo key mới nếu cần |
| `Your credit balance is too low to access the Anthropic API` | Chưa nạp hoặc đã hết credit | Nạp credit (Bước 3) |
| `400` `invalid_request_error`, `You have reached your specified API usage limits` | Chạm spend limit tự đặt | Tăng hoặc bỏ spend limit (3.7) |
| `429` `rate_limit_error` có header `retry-after` | Vượt rate limit, hoặc tăng lưu lượng quá đột ngột (ramp limit) | Chờ đúng số giây trong `retry-after` rồi thử lại; tăng lưu lượng từ từ |
| `429`, `error_code` = `enforced_spend_limit_reached` | Chạm trần chi tiêu tháng của tier | Chờ sang tháng (00:00 UTC ngày 1) hoặc xin nâng tier |
| `404` `not_found_error` | Sai model ID | Kiểm tra model ID ở trang Models overview |
| `413` `request_too_large` | Request vượt 128 MB (Messages API) | Giảm dữ liệu gửi lên |
| `ModuleNotFoundError: No module named 'anthropic'` | Chưa cài SDK, hoặc quên kích hoạt `.venv` | Kích hoạt `.venv` rồi `pip install anthropic` |
| `curl` trên PowerShell báo tham số lạ | `curl` là alias của `Invoke-WebRequest` | Gõ `curl.exe` |

Hai lỗi đầu, ảnh chụp kết quả thật:

![Lỗi khi chưa đặt ANTHROPIC_API_KEY](hinh-anh/term-05-loi-thieu-key.svg)

*Hình 11.1: Chưa đặt biến môi trường: SDK báo lỗi ngay trên máy, chưa gửi request nào nên không tốn tiền.*

![Lỗi 401 khi API key sai](hinh-anh/term-06-loi-401.svg)

*Hình 11.2: Key sai: server trả `401 Unauthorized` với `authentication_error`. Mọi response đều có `request-id`; gửi kèm mã này khi liên hệ support.*

---

## Bước 12 (tuỳ chọn): Đăng nhập bằng ant CLI thay cho API key

Tài liệu chính thức **khuyến nghị cách này cho phát triển trên máy cá nhân**, vì không phải tạo và tự giữ API key:

1. Cài **ant CLI**. Trên Windows, CLI phải cài bên trong **WSL (Windows Subsystem for Linux)** theo hướng dẫn cho Linux. macOS: `brew install anthropics/tap/ant`.
2. Chạy `ant auth login`. Trình duyệt mở ra để đăng nhập Claude Console; lần đầu bạn chọn organization (nếu có nhiều) và workspace.

   > **[Chưa có ảnh]** Trang đăng nhập và chọn workspace mở ra từ `ant auth login`.

3. Sau đó SDK và CLI tự dùng thông tin đăng nhập này, **trừ khi** `ANTHROPIC_API_KEY` đang được đặt (biến môi trường luôn được ưu tiên).
4. Đăng nhập trong WSL thì cũng phải **chạy code trong WSL** để code tìm thấy thông tin đăng nhập.
5. Kiểm tra đang dùng thông tin xác thực nào: `ant auth status`.

Cách này vẫn dùng chung credit của organization, nên **Bước 3 vẫn bắt buộc**. Trên Windows, người mới thường thấy dùng API key (Bước 4, 5) đơn giản hơn.

---

## Bước tiếp theo và tài liệu tham khảo

Học tiếp:

- [Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages): hội thoại nhiều lượt, system prompt, stop reason.
- [Models overview](https://platform.claude.com/docs/en/models/overview): so sánh model theo năng lực và giá.
- Các API khác: **Message Batches API** (xử lý số lượng lớn bất đồng bộ, rẻ hơn 50%), **Token Counting API** (đếm token trước khi gửi), **Models API**, **Files API**, **Skills API**.
- Mẹo tiết kiệm: chọn model vừa đủ cho từng việc (Haiku cho việc đơn giản, Sonnet cho phần lớn ứng dụng, Opus cho suy luận phức tạp), dùng **prompt caching** cho phần nội dung lặp lại, dùng **Batch API** cho việc không cần kết quả ngay.

Tài liệu đã dùng:

| Chủ đề | Link |
|---|---|
| API overview | https://platform.claude.com/docs/en/api/overview |
| Get started with Claude | https://platform.claude.com/docs/en/get-started |
| Get your Claude API key | https://platform.claude.com/docs/en/get-api-key |
| CLI authentication options | https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication |
| SDKs, CLI, and libraries | https://platform.claude.com/docs/en/cli-sdks-libraries/overview |
| Pricing | https://platform.claude.com/docs/en/about-claude/pricing |
| Rate limits | https://platform.claude.com/docs/en/api/rate-limits |
| API credits for Max, Ultra, and Team plans | https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers |
| How do I pay for my Claude API usage? (Help Center) | https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage |
| Supported regions | https://www.anthropic.com/legal/supported-regions |
| Using Python on Windows | https://docs.python.org/3/using/windows.html |
