"""Check the Gemini CLI extension's examples without an account or a model call."""
import json
from decimal import Decimal
from pathlib import Path
import re
import tomllib
import unittest
from urllib.parse import urlsplit, parse_qs

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LANGS = json.loads((HERE / "languages.json").read_text("utf8"))
SDK = json.loads((HERE / "sdks.json").read_text("utf8"))
ROWS = json.loads((HERE / "catalog.json").read_text("utf8"))


def read(name):
    return tomllib.loads((ROOT / "commands" / "metarpc" / f"{name}.toml").read_text("utf8"))


class TestExtension(unittest.TestCase):
    def test_text_only(self):
        manifest = json.loads((ROOT / "gemini-extension.json").read_text("utf8"))
        self.assertEqual(set(manifest), {"name", "version", "description"})
        self.assertEqual(manifest["name"], "metarpc-api-reference")
        self.assertTrue((ROOT / "skills" / manifest["name"] / "SKILL.md").is_file())
        files = list((ROOT / "commands").rglob("*.toml"))
        self.assertEqual(sorted(f.stem for f in files), ["headers", "quotes", "sdk"])
        for f in files:
            cmd = read(f.stem)
            self.assertEqual(set(cmd), {"prompt", "description"})
            self.assertEqual(cmd["prompt"].count("{{args}}"), 1)
            self.assertNotRegex(cmd["prompt"], r"[!@]\{")

    def test_examples(self):
        headers = read("headers")["prompt"]
        quotes = read("quotes")["prompt"]
        for product in ("mt4", "mt5", "tl", "ct"):
            self.check_row(headers, product, "/AccountSummary", ["header APIKey", "header id"])
            path = "/SymbolInfoTick" if product == "mt5" else "/Quote"
            self.check_row(quotes, product, path, ["header APIKey", "header id"])
        self.check_row(headers, "copy", "/CopiersByApiKey", ["header ApiKey"])
        self.check_row(headers, "ea", "/Account/Balance", ["header APIKey"])
        self.check_row(headers, "ea", "/Account/Balance", ["header Authorization (Bearer)"])
        bid, ask = re.search(r"bid (\d\.\d{4}) and ask (\d\.\d{4})", quotes).groups()
        self.assertEqual(Decimal(ask) - Decimal(bid), Decimal("0.0002"))
        self.assertIn("no ask", quotes)

    def check_row(self, prompt, product, path, conditions):
        rows = [r for r in ROWS if r["product"] == product and r["verb"] == "GET" and r["path"] == path]
        self.assertEqual(len(rows), 1)
        self.assertIn(conditions, rows[0]["auth"])
        self.assertIn("GET " + path, prompt)

    def test_directory(self):
        prompt = read("sdk")["prompt"]
        self.assertEqual(sum(map(len, SDK.values())), 41)
        for product, options in SDK.items():
            items = [k + "=" + name + (" (preview)" if preview else "")
                     for k, (name, preview) in options.items()]
            self.assertIn(product + ": " + ", ".join(items) + "\n", prompt)

    def test_guides(self):
        index = (ROOT / "GEMINI-CLI.md").read_text("utf8")
        self.assertEqual(len(LANGS), 16)
        for lang, entry in LANGS.items():
            with self.subTest(lang=lang):
                self.assertIn(f"(docs-mcp/guides/{lang}.md#gemini-cli)", index)
                text = (HERE / "guides" / (lang + ".md")).read_text("utf8").split("## Gemini CLI\n")[1]
                for arg in ("quotes MT4 MT5", "headers MT5 Trade Copier", "sdk ct rust"):
                    self.assertIn("/metarpc:" + arg + " " + entry["language"], text)
                links = re.findall(r"\]\((https://mrpc.pro/[^)]+)\)", text)
                self.assertEqual(len(links), 3)
                for raw in links:
                    url = urlsplit(raw)
                    key = {"/api": "products", "/start/copier": "copier", "/start/ea": "ea"}[url.path]
                    self.assertEqual(parse_qs(url.query), dict(
                        lang=[lang], utm_source=["github"], utm_medium=["referral"],
                        utm_campaign=["gemini_cli_examples"], utm_content=[key + "_" + lang]
                    ))


if __name__ == "__main__":
    unittest.main()
