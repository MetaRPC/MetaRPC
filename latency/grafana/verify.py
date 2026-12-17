"""Recompute all six data panels from the aggregated latency snapshot."""
import csv
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import re
import unittest

HOME = Path(__file__).resolve().parent
LANGUAGES = set("en es pt fr ru zh ja ko vi id th tr ar hi bn ur".split())


class TestSnapshots(unittest.TestCase):
    def test_summaries(self):
        with (HOME.parent / "gaps.csv").open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(sum(int(r["servers"]) for r in rows), 7311)
        self.assertEqual({f.stem for f in HOME.glob("*.json")}, LANGUAGES)
        for lang in sorted(LANGUAGES):
            with self.subTest(lang=lang):
                dashboard = json.loads((HOME / (lang + ".json")).read_text("utf-8"))
                self.assertIsNone(dashboard["uid"])
                self.assertEqual(len(dashboard["panels"]), 9)
                targets = [q for p in dashboard["panels"] for q in p.get("targets", [])]
                self.assertEqual(len(targets), 6)
                for query in targets:
                    self.assertEqual(query["scenarioId"], "csv_content")
                    self.assertEqual(query["datasource"]["type"], "grafana-testdata-datasource")
                counts = [list(csv.reader(q["csvContent"].splitlines())) for q in targets]
                totals = []
                splits = [["platform", "de", "sg", "multiple", "missing"]]
                for platform in ("MT4", "MT5"):
                    splits.append([platform] + [
                        str(sum(int(r["servers"]) for r in rows
                                if r["platform"] == platform and r["group"] == group))
                        for group in splits[0][1:]
                    ])
                self.assertEqual(counts[4], splits)
                for index in range(1, 5):
                    total = sum(int(row[index]) for row in splits[1:])
                    self.assertEqual(counts[index - 1], [["n"], [str(total)]])
                    totals.append(total)
                self.assertEqual(sum(totals), 7311)
                expected = [["margin", "MT4", "MT5"]]
                for cutoff in (1, 5, 10, 20, 50, 100):
                    expected.append([f"{cutoff} ms"] + [
                        str(sum(int(r["servers"]) for r in rows
                                if r["platform"] == platform and r["group"] in {"de", "sg"}
                                and int(r["gap_ms"]) <= cutoff))
                        for platform in ("MT4", "MT5")
                    ])
                self.assertEqual(counts[5], expected)
                links = re.findall(r"\]\((https?://[^)]+)\)", json.dumps(dashboard))
                self.assertEqual(len(links), 4)
                self.assertEqual({urlsplit(u).path for u in links},
                                 {"/broker-ping", "/api", "/tools/copier-sizing"})
                for link in links:
                    parsed = urlsplit(link)
                    self.assertEqual((parsed.scheme, parsed.netloc), ("https", "mrpc.pro"))
                    self.assertEqual(parse_qs(parsed.query)["lang"], [lang])


if __name__ == "__main__":
    unittest.main()
