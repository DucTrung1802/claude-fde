# Clinic Wait Time Checker (prototype)

Dự án xuyên suốt của khoá AI Fluency for Builders (bài 04 đến bài 08). Đây là prototype học tập, chưa triển khai cho người dùng thật. Mã nguồn, test và tài liệu được viết với sự hỗ trợ của Claude (AI), người dùng chịu trách nhiệm rà soát. Yêu cầu: Python 3.11 trở lên (`datetime.fromisoformat` chấp nhận nhiều định dạng hơn từ 3.11).

Nhân viên cập nhật `status.json`. `wait_time.py` sinh ra một trang HTML tĩnh: không JavaScript, không gọi dịch vụ ngoài, không thu thập dữ liệu cá nhân.

## Chạy

```bash
python wait_time.py          # đọc status.json, ghi site/index.html
python -m unittest -v        # 17 test, mỗi test gắn mã AT-x (acceptance test)
python a11y_audit.py --all-states   # audit accessibility cho cả 5 trạng thái
```

`site/index.html` trong repo được sinh với giờ giả lập 09:40 ngày 2026-12-01 để dữ liệu mẫu không bị coi là "cũ". Khi chạy thật, `wait_time.py` dùng giờ hiện tại.

## Vận hành (điều bắt buộc nếu triển khai)

Trang là tĩnh nên "N phút trước" chỉ đúng tại thời điểm build. Phải chạy lại `python wait_time.py` định kỳ (ví dụ mỗi 5 phút bằng scheduler), nếu không trang sẽ không bao giờ chuyển sang trạng thái "Thông tin có thể đã cũ". Vì vậy trang luôn ghi kèm giờ cụ thể ("Cập nhật lúc 09:30").

## Các file

| File | Vai trò |
|---|---|
| `wait_time.py` | Logic (`describe`) và render HTML (v2) |
| `test_wait_time.py` | Acceptance tests |
| `a11y_audit.py` | Kiểm tra accessibility tự động (chỉ phần máy kiểm được) |
| `status.json` | Dữ liệu mẫu |
| `v1/index.html` | Đầu ra bản build đầu tiên (Part 2), giữ lại làm bằng chứng cho bài 07 |
| `site/index.html` | Đầu ra bản hiện tại (v2) |
