"""Offline checks for workspace snippet generation and guide coverage."""
import json
import re
import unittest
from urllib.parse import urlsplit, parse_qs

from build import HERE, PRODUCTS, SCOPES, generate


class EditorTests(unittest.TestCase):
    def test_published_file_and_scopes(self):
        actual = json.loads((HERE / "metarpc.code-snippets").read_bytes())
        self.assertEqual(actual, generate())
        self.assertEqual(len(actual), 54)
        pairs = {(v["prefix"], v["scope"]) for v in actual.values()}
        self.assertEqual(pairs, {(row[-1], scope) for row in PRODUCTS.values() for scope in SCOPES})

    def test_only_the_expected_read_endpoint(self):
        for snippet in generate().values():
            body = "\n".join(snippet["body"])
            spec, domain, method, _ = next(p for p in PRODUCTS.values() if p[3] == snippet["prefix"])
            self.assertEqual(re.findall(r"https?://[\w./?=-]+", body), [f"https://{domain}.mrpc.pro/{method}"])
            self.assertNotRegex(body, r"@(key|url|id)\b|(?<!\\)\$")
            self.assertNotRegex(body, r"\b(POST|DELETE|PUT|PATCH)\b")
            self.assertIn("ApiKey" if spec == "copy" else "APIKey", body)
            self.assertIn("MRPC_API_KEY", body)
            self.assertEqual("MRPC_TERMINAL_ID" in body, method == "AccountSummary")
            if spec in ("ct", "tl"):
                self.assertIn("Demo only", body)

    def test_guide_matrix(self):
        languages = json.loads((HERE.parent / "docs-mcp/languages.json").read_bytes())
        self.assertEqual(set(languages), {p.stem for p in (HERE / "guides").glob("*.md")})
        for lang in languages:
            path = HERE / "guides" / (lang + ".md")
            text = path.read_text(encoding="utf-8")
            self.assertIn("guides/" + lang + ".md", (HERE / "README.md").read_text(encoding="utf-8"))
            for _, _, _, prefix in PRODUCTS.values():
                self.assertIn(prefix, text)
            links = re.findall(r"\]\(([^)]+)\)", text)
            self.assertEqual(len({u for u in links if u.startswith("https://mrpc.pro/")}), 14)
            for url in links:
                u = urlsplit(url)
                if not u.scheme:
                    self.assertTrue((path.parent / u.path).is_file(), url)
                if u.hostname == "mrpc.pro":
                    q = parse_qs(u.query)
                    self.assertEqual(q["lang"], [lang])
                    self.assertEqual(q["utm_source"], ["github"])
                    self.assertEqual(q["utm_campaign"], ["editor_snippets"])


if __name__ == "__main__":
    unittest.main()
