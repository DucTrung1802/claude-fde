"""Audit accessibility tối thiểu cho trang HTML tĩnh (chỉ dùng thư viện chuẩn).

Chạy:  python a11y_audit.py site/index.html   |   python a11y_audit.py --all-states
Thoát mã 1 nếu có mục FAIL.

Phạm vi: những gì kiểm được bằng máy trên HTML/CSS tĩnh. KHÔNG thay thế việc thử
bằng screen reader thật, bàn phím thật và điện thoại thật (xem phần "Chưa kiểm" trong bài tập).
Mỗi mục có nguồn: WCAG 2.2 AA (bắt buộc) hoặc SPEC (yêu cầu thêm của design spec dự án).
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path


# ---------- contrast (công thức WCAG 2.x) ----------
def _hex_to_rgb(value):
    value = value.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def _lum(rgb):
    def chan(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    l1, l2 = sorted((_lum(_hex_to_rgb(fg)), _lum(_hex_to_rgb(bg))), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


# ---------- parse HTML ----------
class _Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []  # (tag, attrs)
        self.css = ""
        self._in_style = False
        self.text = []
        self._stack = []
        self.anchors = []  # (href, text)
        self._anchor = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag == "style":
            self._in_style = True
        if tag == "a":
            self._anchor = [attrs.get("href", ""), ""]

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False
        if tag == "a" and self._anchor:
            self.anchors.append(tuple(self._anchor))
            self._anchor = None

    def handle_data(self, data):
        if self._in_style:
            self.css += data
        else:
            self.text.append(data)
            if self._anchor is not None:
                self._anchor[1] += data


def _rules(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    # đủ cho CSS phẳng + @media/:focus-visible; không xử lý lồng sâu
    out = []
    for sel, body in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
        props = {}
        for decl in body.split(";"):
            if ":" in decl:
                k, v = decl.split(":", 1)
                props[k.strip().lower()] = v.strip().lower()
        out.append((sel.strip().lower(), props))
    return out


def _px(value, base=16.0):
    m = re.fullmatch(r"([\d.]+)(px|rem|em)?", value.strip())
    if not m:
        return None
    n = float(m.group(1))
    return n * base if m.group(2) in ("rem", "em") else n


def audit(html):
    page = _Page()
    page.feed(html)
    rules = _rules(page.css)
    tags = page.tags
    results = []  # (status, source, rule, detail)

    def add(ok, source, rule, detail=""):
        results.append(("PASS" if ok else "FAIL", source, rule, detail))

    html_attrs = next((a for t, a in tags if t == "html"), {})
    add(bool(html_attrs.get("lang")), "WCAG 3.1.1", "Có thuộc tính lang trên <html>", html_attrs.get("lang", "thiếu"))
    add(any(t == "title" for t, _ in tags), "WCAG 2.4.2", "Có <title>")
    viewport = next((a.get("content", "") for t, a in tags if t == "meta" and a.get("name") == "viewport"), "")
    add("width=device-width" in viewport, "SPEC", "Có viewport responsive", viewport or "thiếu")
    add(
        "user-scalable=no" not in viewport.replace(" ", "") and "maximum-scale=1" not in viewport.replace(" ", ""),
        "WCAG 1.4.4",
        "Không chặn người dùng phóng to",
    )
    add(sum(1 for t, _ in tags if t == "h1") == 1, "WCAG 1.3.1", "Đúng một <h1>")
    add(any(t == "main" for t, _ in tags), "SPEC", "Có landmark <main>")
    add(not any(t == "script" for t, _ in tags), "SPEC", "Không dùng JavaScript")

    # contrast: mọi rule có color
    body_bg = "#ffffff"
    for sel, props in rules:
        if sel == "body" and "background" in props:
            body_bg = props["background"].split()[0]
    bad = []
    checked = 0
    for sel, props in rules:
        fg = props.get("color")
        if fg and fg.startswith("#"):
            bg = (props.get("background") or props.get("background-color") or body_bg).split()[0]
            if not bg.startswith("#"):
                continue
            checked += 1
            ratio = contrast(fg, bg)
            if ratio < 4.5:
                bad.append(f"{sel}: {fg} trên {bg} = {ratio:.2f}")
    add(not bad, "WCAG 1.4.3", f"Tương phản chữ >= 4.5:1 ({checked} cặp màu kiểm)", "; ".join(bad))

    # cỡ chữ
    small = []
    body_size = 16.0
    for sel, props in rules:
        if sel == "body" and "font-size" in props:
            body_size = _px(props["font-size"]) or 16.0
    for sel, props in rules:
        if "font-size" in props:
            px = _px(props["font-size"], body_size)
            if px is not None and px < 16:
                small.append(f"{sel}: {props['font-size']} (= {px:.1f}px)")
    add(not small and body_size >= 16, "SPEC", "Mọi chữ >= 16px", "; ".join(small))

    # số điện thoại phải bấm gọi được
    plain = " ".join(page.text)
    phone_in_text = re.search(r"\b0\d{2,3}[ .]?\d{3,4}[ .]?\d{3,4}\b", plain)
    tel_links = [a for a in page.anchors if a[0].startswith("tel:")]
    if phone_in_text:
        add(bool(tel_links), "SPEC", "Số điện thoại là liên kết tel: bấm gọi được", phone_in_text.group(0))
    else:
        add(True, "SPEC", "Số điện thoại là liên kết tel: (trang này không hiển thị số)")

    if page.anchors:
        a_rules = [p for s, p in rules if re.search(r"(^|[\s,])a(\.[\w-]+)?($|[\s,:])", s)]
        heights = [_px(p.get("min-height", "")) for p in a_rules if p.get("min-height")]
        add(any(h and h >= 48 for h in heights), "WCAG 2.5.8 / SPEC", "Vùng bấm của liên kết >= 48px", f"min-height: {heights or 'không đặt'}")
        css = page.css.lower()
        add(
            ":focus-visible" in css or ":focus" in css,
            "WCAG 2.4.7",
            "Có kiểu hiển thị focus cho bàn phím",
        )
        add("outline:none" not in css.replace(" ", "") and "outline:0" not in css.replace(" ", ""), "WCAG 2.4.7", "Không xoá outline mặc định")

    return results


def render_all_states():
    """Sinh trang cho cả 5 trạng thái để audit từng cái (không chỉ trạng thái mặc định)."""
    from datetime import datetime, timedelta, timezone

    import wait_time as wt

    now = datetime(2026, 12, 1, 9, 40, tzinfo=timezone(timedelta(hours=7)))
    base = {
        "clinic_name": "Phòng khám mẫu",
        "is_open": True,
        "wait_minutes": 27,
        "updated_at": "2026-12-01T09:30:00+07:00",
        "phone": "028 0000 0000",
        "hours": "07:30 - 17:00",
    }
    variants = {
        "waiting": {},
        "zero": {"wait_minutes": 0},
        "closed": {"is_open": False},
        "stale": {"updated_at": "2026-12-01T08:00:00+07:00"},
        "no_data": {"wait_minutes": None},
    }
    for name, extra in variants.items():
        st = {**base, **extra}
        yield name, wt.render_html(wt.describe(st, now), st)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--all-states":
        pages = list(render_all_states())
    else:
        pages = [(argv[0], Path(argv[0]).read_text(encoding="utf-8"))]
    total_fail = 0
    for name, html in pages:
        results = audit(html)
        fails = [r for r in results if r[0] == "FAIL"]
        total_fail += len(fails)
        print(f"== {name}: {len(results) - len(fails)}/{len(results)} PASS")
        for status, source, rule, detail in results:
            if status == "FAIL" or len(pages) == 1:
                print(f"  [{status}] ({source}) {rule}" + (f" -> {detail}" if detail else ""))
    print(f"\nTổng: {total_fail} mục FAIL")
    return 1 if total_fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
