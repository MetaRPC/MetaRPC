import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit, parse_qs

import lookup as m


class TestReference(unittest.TestCase):
    def test_exact_lookup(self):
        self.assertEqual(len(m.ROWS), 337)
        for row in m.ROWS:
            q = row["verb"] + " " + row["path"]
            r = m.lookup_method(q, row["product"])
            self.assertEqual(r["results"][0], row)
            self.assertIn(row["product"], r["references"])

    def test_no_network_and_paging(self):
        with patch("socket.socket", side_effect=AssertionError):
            for verb in {r["verb"] for r in m.ROWS}:
                rows, start = [], 0
                while start is not None:
                    page = m.lookup_method(verb, offset=start)
                    rows.extend(page["results"])
                    start = page["next_offset"]
                self.assertCountEqual(rows, [r for r in m.ROWS if r["verb"] == verb])
            self.assertFalse(m.lookup_method("/does-not-exist")["results"])
            for name in ("", " ", "https://example.org", "/Quote?id=fake", "a"*81, "id: x"):
                self.assertRaises(ValueError, m.lookup_method, name)
            self.assertRaises(ValueError, m.lookup_method, "Connect", offset=-1)

    def test_required_and_alternative_auth(self):
        for product in ("mt4", "mt5", "ct", "tl"):
            row = m.lookup_method("AccountSummary", product)["results"][0]
            self.assertEqual(row["auth"], [["header APIKey", "header id"]])
            self.assertTrue(m.lookup_method("POST /Connect", product)["results"][0]["body"])
        row = m.lookup_method("/CopiersByApiKey", "copy")["results"][0]
        self.assertEqual(row["auth"], [["header ApiKey"], ["query apiKey"]])
        row = m.lookup_method("/Account/Terminals", "ea")["results"][0]
        self.assertEqual(row["auth"], [["header APIKey"], ["header Authorization (Bearer)"]])

    def test_guide_matrix(self):
        self.assertEqual(len(m.LANG), 16)
        self.assertEqual(sum(map(len, m.SDKS.values())), 41)
        for lang in m.LANG:
            self.assertTrue((m.HERE / "guides" / (lang+".md")).is_file())
            for key, clients in m.SDKS.items():
                for client in clients:
                    result = m.sdk_guide(key, client, lang)
                    uri = urlsplit(result["guide"])
                    self.assertEqual(uri.hostname, "mrpc.pro")
                    self.assertEqual(parse_qs(uri.query)["lang"], [lang])
                    self.assertEqual(result["demo_only"], key in ("ct", "tl"))
                    self.assertEqual(parse_qs(uri.query).get("platform"),
                                     ["mt4"] if key == "mt4" else None)
                    self.assertEqual(uri.fragment, {"copy": "copier", "ct": "sdk-directory",
                                                     "tl": "sdk-directory"}.get(key, key))
        self.assertNotIn("curl", m.sdk_guide("mt4", "curl")["available_clients"])
        self.assertEqual([], m.sdk_guide("ea", "rust")["available_clients"])

    def test_cli_outside_working_directory(self):
        result = subprocess.check_output([sys.executable, "-I", "-S", "-X", "utf8",
                                         str(m.HERE / "lookup.py"), "--method", "Quote",
                                         "--lang", "th", "--product", "mt4"], cwd=m.HERE.parent)
        self.assertEqual(json.loads(result)["notice"], m.LANG["th"]["notice"])


if __name__ == "__main__":
    unittest.main()
