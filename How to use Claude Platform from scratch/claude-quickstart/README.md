# claude-quickstart: project mẫu gọi Claude API

Project nhỏ nhất để gọi Claude một lần với message `say 'hi'` rồi in câu trả lời và số token đã dùng. Hướng dẫn đầy đủ từng bước (tạo tài khoản, nạp credit, tạo API key, cài Python và VS Code) nằm ở file [../Hướng dẫn gọi Claude API từ đầu.md](<../Hướng dẫn gọi Claude API từ đầu.md>).

## Các file

| File | Dùng để |
|---|---|
| `quickstart.py` | Code Python gọi Messages API bằng Claude SDK |
| `requirements.txt` | Danh sách thư viện cần cài (chỉ có `anthropic`) |
| `body.json` | Body JSON cho cách gọi bằng cURL (tuỳ chọn) |
| `.vscode/extensions.json` | Gợi ý VS Code cài extension Python khi mở project |
| `.gitignore` | Không đưa `.venv/` và `.env` lên Git |

## Chạy nhanh trong VS Code (Windows)

Điều kiện: đã có credit trong Claude Console và đã đặt biến môi trường `ANTHROPIC_API_KEY` (Bước 3 đến Bước 5 của hướng dẫn).

1. VS Code: **File › Open Folder...** và chọn thư mục `claude-quickstart` này.
2. Mở terminal: **Terminal › New Terminal** (Ctrl+`), rồi chạy:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. **Ctrl+Shift+P › Python: Select Interpreter**, chọn dòng có `('.venv': venv)`.
4. Mở `quickstart.py`, bấm nút **▶ Run Python File** ở góc trên bên phải.

Mỗi lần chạy là một request thật lên Claude API và bị trừ credit (khoảng dưới 1 cent với `claude-opus-5-5`).
