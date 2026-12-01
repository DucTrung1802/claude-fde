"""Acceptance tests cho Clinic Wait Time Checker.

Mỗi test gắn mã AT-x khớp với bảng acceptance tests trong
exercises/05. Description & building great things.md.
Chạy: python -m unittest -v
"""
import re
import unittest
from datetime import datetime, timedelta, timezone

import wait_time as wt

TZ = timezone(timedelta(hours=7))
NOW = datetime(2026, 12, 1, 9, 40, tzinfo=TZ)


def status(**overrides):
    base = {
        "clinic_name": "Phòng khám mẫu",
        "is_open": True,
        "wait_minutes": 27,
        "updated_at": "2026-12-01T09:30:00+07:00",  # 10 phút trước NOW
        "phone": "028 0000 0000",
        "hours": "07:30 - 17:00",
    }
    base.update(overrides)
    return base


def page(**overrides):
    s = status(**overrides)
    return wt.render_html(wt.describe(s, NOW), s)


class TestStates(unittest.TestCase):
    def test_at1_normal_wait_is_rounded_to_five_minutes(self):
        v = wt.describe(status(wait_minutes=27), NOW)
        self.assertEqual(v["state"], "waiting")
        self.assertEqual(v["headline"], "Khoảng 25 phút")

    def test_at1_small_wait_never_shows_zero_minutes(self):
        v = wt.describe(status(wait_minutes=1), NOW)
        self.assertEqual(v["headline"], "Khoảng 5 phút")

    def test_at3_shows_clock_time_and_age_so_patient_can_judge_freshness(self):
        v = wt.describe(status(), NOW)  # cập nhật 09:30, bây giờ 09:40
        self.assertEqual(v["updated_text"], "Cập nhật lúc 09:30 (10 phút trước)")

    def test_at3_stale_view_also_shows_clock_time(self):
        v = wt.describe(status(updated_at="2026-12-01T08:55:00+07:00"), NOW)
        self.assertIn("08:55", v["updated_text"])

    def test_edge_zero_wait_says_no_wait(self):
        v = wt.describe(status(wait_minutes=0), NOW)
        self.assertEqual(v["state"], "zero")
        self.assertNotIn("0 phút", v["headline"])

    def test_at6_closed_shows_hours_not_a_wait_time(self):
        v = wt.describe(status(is_open=False, wait_minutes=40), NOW)
        self.assertEqual(v["state"], "closed")
        self.assertIn("07:30 - 17:00", v["detail"])
        self.assertNotIn("phút", v["headline"])

    def test_edge_closed_wins_even_when_data_is_missing(self):
        v = wt.describe({"is_open": False}, NOW)
        self.assertEqual(v["state"], "closed")

    def test_at3_stale_data_warns_and_asks_to_call(self):
        v = wt.describe(status(updated_at="2026-12-01T08:55:00+07:00"), NOW)  # 45 phút trước
        self.assertEqual(v["state"], "stale")
        self.assertTrue(v["call"])
        self.assertNotIn("Khoảng", v["headline"])

    def test_at3_exactly_30_minutes_is_still_fresh(self):
        v = wt.describe(status(updated_at="2026-12-01T09:10:00+07:00"), NOW)
        self.assertEqual(v["state"], "waiting")

    def test_edge_no_data_variants_all_fall_back_to_call_us(self):
        bad = [
            {},
            None,
            "not a dict",
            status(wait_minutes=None),
            status(wait_minutes="25"),
            status(wait_minutes=-5),
            status(wait_minutes=float("nan")),
            status(wait_minutes=99999),
            status(wait_minutes=True),
            status(updated_at="hôm qua"),
            status(updated_at="2026-12-01T09:30:00"),  # thiếu múi giờ
            status(updated_at="2026-12-01T12:00:00+07:00"),  # ở tương lai
            status(is_open="yes"),
        ]
        for s in bad:
            with self.subTest(status=s):
                v = wt.describe(s, NOW)
                self.assertEqual(v["state"], "no_data")
                self.assertTrue(v["call"])

    def test_edge_small_clock_skew_is_tolerated(self):
        v = wt.describe(status(updated_at="2026-12-01T09:43:00+07:00"), NOW)  # 3 phút tương lai
        self.assertEqual(v["state"], "waiting")
        self.assertEqual(v["updated_text"], "Vừa cập nhật lúc 09:43")


class TestPage(unittest.TestCase):
    STATES = {
        "waiting": {},
        "zero": {"wait_minutes": 0},
        "closed": {"is_open": False},
        "stale": {"updated_at": "2026-12-01T08:00:00+07:00"},
        "no_data": {"wait_minutes": None},
    }

    def each_page(self):
        for name, overrides in self.STATES.items():
            yield name, page(**overrides)

    def test_at2_page_is_small_and_needs_no_javascript(self):
        for name, html in self.each_page():
            with self.subTest(state=name):
                self.assertLess(len(html.encode("utf-8")), 100 * 1024)
                self.assertNotIn("<script", html.lower())

    def test_at5_no_external_requests_no_forms_no_cookies(self):
        for name, html in self.each_page():
            with self.subTest(state=name):
                self.assertIsNone(re.search(r'(src|href|action)\s*=\s*["\']?https?://', html, re.I))
                self.assertNotIn("<form", html.lower())
                self.assertNotIn("<input", html.lower())
                self.assertNotIn("cookie", html.lower())
                self.assertNotIn("@import", html.lower())

    def test_at7_emergency_notice_on_every_state(self):
        for name, html in self.each_page():
            with self.subTest(state=name):
                self.assertIn("115", html)

    def test_at4_phone_shown_whenever_we_ask_patient_to_call(self):
        for name in ("stale", "no_data"):
            with self.subTest(state=name):
                self.assertIn("028 0000 0000", page(**self.STATES[name]))

    def test_html_is_escaped(self):
        html = page(clinic_name="<b>x</b>&", phone="<i>")
        self.assertNotIn("<b>x</b>", html)
        self.assertIn("&lt;b&gt;x&lt;/b&gt;&amp;", html)


class TestBuild(unittest.TestCase):
    def test_missing_or_broken_status_file_still_produces_a_page(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            out = d / "site" / "index.html"
            html = wt.build(d / "does-not-exist.json", out, now=NOW)
            self.assertIn("Chưa có thông tin thời gian chờ", html)
            self.assertTrue(out.exists())

            (d / "broken.json").write_text("{not json", encoding="utf-8")
            html = wt.build(d / "broken.json", out, now=NOW)
            self.assertIn("Chưa có thông tin thời gian chờ", html)


if __name__ == "__main__":
    unittest.main()
