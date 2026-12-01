"""Clinic Wait Time Checker (prototype).

Đọc status.json do nhân viên phòng khám cập nhật, sinh ra MỘT trang HTML tĩnh
(không JavaScript, không gọi dịch vụ bên ngoài, không thu thập dữ liệu cá nhân).

Dùng:
    python wait_time.py            # đọc status.json, ghi site/index.html
    python -m unittest -v          # chạy test
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

STALE_AFTER = timedelta(minutes=30)  # quá 30 phút thì coi là có thể đã cũ
MAX_FUTURE_SKEW = timedelta(minutes=5)  # đồng hồ lệch quá 5 phút về tương lai thì không tin
MAX_WAIT_MINUTES = 600


# --------------------------------------------------------------------------
# Logic: biến dữ liệu thô thành "view" (state + câu chữ). Không đụng tới HTML.
# --------------------------------------------------------------------------
def _parse_time(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else None  # bắt buộc có múi giờ


def _valid_wait(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if value != value or value < 0 or value > MAX_WAIT_MINUTES:  # NaN, âm, vô lý
        return None
    return value


def _round_to_five(minutes):
    return max(5, int(round(minutes / 5.0)) * 5)


def describe(status, now):
    """Trả về dict: state, headline, detail, updated_text, call.

    state ∈ {"closed", "no_data", "stale", "zero", "waiting"}
    Thứ tự ưu tiên: closed > no_data > stale > zero > waiting.
    """
    status = status if isinstance(status, dict) else {}
    hours = status.get("hours") or ""

    if status.get("is_open") is False:
        detail = f"Giờ mở cửa: {hours}." if hours else "Phòng khám hiện chưa nhận bệnh nhân."
        return _view("closed", "Hãy quay lại vào giờ mở cửa", detail, None, call=False)

    wait = _valid_wait(status.get("wait_minutes"))
    updated = _parse_time(status.get("updated_at"))
    if status.get("is_open") is not True or wait is None or updated is None:
        return _view(
            "no_data",
            "Chưa có thông tin thời gian chờ",
            "Vui lòng gọi điện cho phòng khám để hỏi.",
            None,
            call=True,
        )

    age = now - updated
    if age < -MAX_FUTURE_SKEW:
        return _view(
            "no_data",
            "Chưa có thông tin thời gian chờ",
            "Vui lòng gọi điện cho phòng khám để hỏi.",
            None,
            call=True,
        )
    age = max(age, timedelta(0))
    minutes_ago = int(age.total_seconds() // 60)
    # Trang tĩnh chỉ đúng tại thời điểm build, nên luôn kèm GIỜ CỤ THỂ để bệnh nhân tự đánh giá độ mới.
    clock = updated.strftime("%H:%M")
    updated_text = f"Vừa cập nhật lúc {clock}" if minutes_ago < 1 else f"Cập nhật lúc {clock} ({minutes_ago} phút trước)"

    if age > STALE_AFTER:
        return _view(
            "stale",
            "Thông tin có thể đã cũ",
            "Thời gian chờ hiện tại có thể khác. Vui lòng gọi điện để hỏi trước khi đến.",
            updated_text,
            call=True,
        )
    if wait == 0:
        return _view("zero", "Không phải chờ", "Bạn có thể đến khám ngay bây giờ.", updated_text, call=False)

    return _view(
        "waiting",
        f"Khoảng {_round_to_five(wait)} phút",
        "Tính từ lúc bạn đăng ký ở quầy đến lúc được gọi vào khám.",
        updated_text,
        call=False,
    )


def _view(state, headline, detail, updated_text, call):
    return {"state": state, "headline": headline, "detail": detail, "updated_text": updated_text, "call": call}


# --------------------------------------------------------------------------
# Render HTML (bản v2: theo design spec của Part 3 - xem bài tập 07)
# --------------------------------------------------------------------------
# state -> (nhãn ngắn, ký hiệu, màu chữ, màu nền). Trạng thái luôn có CHỮ + KÝ HIỆU,
# màu chỉ là lớp bổ sung (không dựa vào màu đơn thuần).
STATE_STYLE = {
    "waiting": ("Đang mở cửa", "⏱", "#0b3d75", "#e8f1fb"),
    "zero": ("Đang mở cửa", "✔", "#0f5b25", "#e6f4ea"),
    "closed": ("Đang đóng cửa", "✖", "#3d4650", "#eceff2"),
    "stale": ("Lưu ý", "⚠", "#7a4300", "#fff4e0"),
    "no_data": ("Lưu ý", "⚠", "#7a4300", "#fff4e0"),
}


def _tel(number):
    return "tel:" + "".join(ch for ch in number if ch.isdigit() or ch == "+")


def render_html(view, status):
    name = escape(status.get("clinic_name") or "Phòng khám")
    phone = status.get("phone") or ""
    label, symbol, fg, bg = STATE_STYLE[view["state"]]
    css = (
        "body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;font-size:1.125rem;line-height:1.5;"
        "margin:0;padding:1rem;max-width:32rem;color:#1a1a1a;background:#ffffff}"
        ".clinic{margin:0 0 1rem;font-size:1rem;color:#4a5560}"
        f".state{{padding:1rem;border-radius:.5rem;color:{fg};background:{bg};border:2px solid {fg}}}"
        ".label{margin:0;font-size:1rem;font-weight:700}"
        "h1{margin:.25rem 0 .5rem;font-size:2.5rem;line-height:1.15;text-wrap:balance}"
        ".detail{margin:0;font-size:1.125rem}"
        ".updated{margin:.75rem 0 0;font-size:1rem;color:#4a5560}"
        "a.btn{display:flex;align-items:center;justify-content:center;min-height:3.5rem;margin-top:1rem;"
        "padding:0 1rem;border-radius:.5rem;font-size:1.25rem;font-weight:700;text-decoration:none;"
        "color:#ffffff;background:#0b3d75}"
        "a:focus-visible{outline:3px solid #1a1a1a;outline-offset:3px}"
        ".emergency{margin-top:2rem;padding:1rem;border:2px solid #8a1c1c;border-radius:.5rem;font-size:1.125rem}"
        ".emergency a{color:#8a1c1c;font-weight:700}"
    )
    parts = [
        "<!DOCTYPE html>",
        '<html lang="vi">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>Thời gian chờ - {name}</title>",
        f"<style>{css}</style>",
        "</head>",
        "<body>",
        "<main>",
        f'<p class="clinic">{name}</p>',
        '<section class="state">',
        f'<p class="label"><span aria-hidden="true">{symbol}</span> {escape(label)}</p>',
        f'<h1>{escape(view["headline"])}</h1>',
        f'<p class="detail">{escape(view["detail"])}</p>',
    ]
    if view["updated_text"]:
        parts.append(f'<p class="updated">{escape(view["updated_text"])}</p>')
    parts.append("</section>")
    if view["call"] and phone:
        parts.append(f'<a class="btn" href="{escape(_tel(phone))}">Gọi {escape(phone)}</a>')
    parts += [
        '<p class="emergency">Nếu khẩn cấp, đừng chờ: '
        '<a href="tel:115">gọi 115</a> hoặc đến cấp cứu gần nhất.</p>',
        "</main>",
        "</body>",
        "</html>",
    ]
    return "\n".join(parts) + "\n"


# --------------------------------------------------------------------------
def load_status(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def build(status_path, out_path, now=None):
    now = now or datetime.now(timezone.utc)
    status = load_status(status_path)
    html = render_html(describe(status, now), status)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(html, encoding="utf-8")
    return html


if __name__ == "__main__":
    here = Path(__file__).parent
    build(here / "status.json", here / "site" / "index.html")
    print("Đã ghi", here / "site" / "index.html", file=sys.stderr)
