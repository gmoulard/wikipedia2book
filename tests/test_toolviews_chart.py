# This file is part of Wikipedia2Book
# <https://github.com/gmoulard/wikipedia2book>.
# Copyright (c) 2026 Guillaume Moulard.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, version 3.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import toolviews_chart


def rows(pairs):
    return {day: {"date": day, "hits": str(hits)} for day, hits in pairs}


class ToolviewsChartTest(unittest.TestCase):
    def test_daily_and_monthly_charts(self):
        page = toolviews_chart.build_page(rows([("2026-11-30", 5), ("2026-12-01", 7), ("2026-12-02", 1)]))
        charts = re.findall(r"```mermaid\n(.*?)```", page, re.S)
        self.assertEqual(len(charts), 2)
        self.assertIn('x-axis ["30/11", "1/12", "2"]', charts[0])
        self.assertIn("Daily hits 30/11/2026 - 02/12/2026", charts[0])
        self.assertIn("bar [5, 7, 1]", charts[0])
        self.assertIn("0 --> 9", charts[0])
        self.assertIn('x-axis ["2026-11", "2026-12"]', charts[1])
        self.assertIn("bar [5, 8]", charts[1])
        self.assertIn("**13**", page)
        self.assertIn('"showDataLabel": true', charts[0])
        self.assertNotIn("unique", page.lower())

    def test_daily_chart_keeps_last_days_only(self):
        days = [(f"2026-{month:02d}-{day:02d}", 1) for month in (1, 2, 3, 4) for day in range(1, 29)]
        page = toolviews_chart.build_page(rows(days))
        daily = re.findall(r"```mermaid\n(.*?)```", page, re.S)[0]
        labels = re.search(r"x-axis \[(.*)\]", daily).group(1).split(", ")
        self.assertEqual(len(labels), toolviews_chart.DAILY_DAYS)
        self.assertEqual(labels[-1], '"28\u200b\u200b"')
        self.assertEqual(labels[0], '"23/2"')

    def test_monthly_chart_keeps_24_months_and_fills_gaps(self):
        days = [(f"{year}-{month:02d}-01", 1) for year in (2023, 2024, 2025, 2026) for month in range(1, 13) if (year, month) != (2026, 6)]
        page = toolviews_chart.build_page(rows(days))
        monthly = re.findall(r"```mermaid\n(.*?)```", page, re.S)[1]
        labels = re.search(r"x-axis \[(.*)\]", monthly).group(1).split(", ")
        self.assertEqual(len(labels), toolviews_chart.MONTHLY_MONTHS)
        self.assertEqual((labels[0], labels[-1]), ('"2025-01"', '"2026-12"'))
        self.assertIn("1, 1, 0, 1", re.search(r"bar \[(.*)\]", monthly).group(1))

    def test_hits_are_blue_and_pdf_generations_green(self):
        generations = {("2026-11-15T07", "wikipedia2book-a", "done"): 3, ("2026-12-01T07", "wikipedia2book-a", "done"): 2}
        page = toolviews_chart.build_page(rows([("2026-11-30", 5)]), {}, generations)
        charts = re.findall(r"```mermaid\n(.*?)```", page, re.S)
        colors = {re.search(r'title "([^"]+?)(?: \d|")', chart).group(1): re.search(r'"plotColorPalette": "([^"]+)"', chart).group(1) for chart in charts}
        self.assertEqual(colors, {"Hourly generations (UTC)": toolviews_chart.PDF_COLOR, "Daily generations": toolviews_chart.PDF_COLOR, "Daily hits": toolviews_chart.HITS_COLOR, "Monthly hits": toolviews_chart.HITS_COLOR, "Monthly PDF generations": toolviews_chart.PDF_COLOR})
        monthly_pdfs = re.search(r"```mermaid\n([^`]*Monthly PDF generations[^`]*)```", page).group(1)
        self.assertIn('x-axis ["2026-11", "2026-12"]', monthly_pdfs)
        self.assertIn("bar [3, 2]", monthly_pdfs)

    def test_all_zero_axis_is_valid(self):
        page = toolviews_chart.build_page(rows([("2026-11-01", 0)]))
        self.assertIn("0 --> 2", page)

    def test_empty_or_missing_csv_fails(self):
        with self.assertRaises(ValueError):
            toolviews_chart.build_page({})
        with tempfile.TemporaryDirectory() as tmp:
            sys.argv = ["toolviews_chart.py", str(Path(tmp) / "absent.csv"), str(Path(tmp) / "stats.md")]
            self.assertEqual(toolviews_chart.main(), 1)
            self.assertFalse((Path(tmp) / "stats.md").exists())


if __name__ == "__main__":
    unittest.main()
