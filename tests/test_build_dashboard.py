import json
import re
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "dashboard"))


class MaintenanceDashboardBuildTests(unittest.TestCase):
    def test_load_rows_decodes_korean_csv_and_normalizes_numbers(self):
        import build_dashboard

        source = ROOT / "합본" / "Module6_Codex데이터자동화_실습자료" / "장비유지보수_2022-2024.csv"

        rows = build_dashboard.load_maintenance_rows(source)

        self.assertEqual(len(rows), 229)
        self.assertEqual(rows[0]["날짜"], "2022-01-05")
        self.assertIn("장비명", rows[0])
        self.assertIn("이상유형", rows[0])
        self.assertIsInstance(rows[0]["비용_원"], int)
        self.assertIsInstance(rows[0]["수리시간_시간"], float)
        self.assertEqual(rows[0]["월"], "2022-01")

    def test_build_dashboard_html_embeds_data_and_has_no_external_dependencies(self):
        import build_dashboard

        with tempfile.TemporaryDirectory(dir="C:\\tmp") as tmp:
            output = Path(tmp) / "maintenance-dashboard.html"
            build_dashboard.build_dashboard(output)
            html = output.read_text(encoding="utf-8")

        self.assertIn("장비 유지보수 현황 대시보드", html)
        self.assertIn("총 유지보수 건수", html)
        self.assertIn("월별 유지보수 비용 추이", html)
        self.assertNotIn("https://", html)
        self.assertNotIn("http://", html)

        match = re.search(
            r'<script id="maintenance-data" type="application/json">(.+?)</script>',
            html,
            re.DOTALL,
        )
        self.assertIsNotNone(match)
        data = json.loads(match.group(1))
        self.assertEqual(len(data), 229)
        self.assertIn("CNC선반1호", html)
        self.assertIn("연도", html)
        self.assertIn("설치위치", html)
        self.assertIn("이상유형", html)


if __name__ == "__main__":
    unittest.main()
