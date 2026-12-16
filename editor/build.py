"""Build the VS Code workspace snippets with Python 3.9+ using local API metadata."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPES = ["python", "javascript", "go", "java", "ruby", "rust", "cpp", "csharp", "shellscript"]
PRODUCTS = {
    # product in catalog, domain prefix, method, completion prefix
    "MT5": ("mt5", "mt5", "AccountSummary", "mrpc-mt5"),
    "MT4": ("mt4", "mt4", "AccountSummary", "mrpc-mt4"),
    "Trade Copier": ("copy", "copy", "CopiersByApiKey", "mrpc-copier"),
    "cTrader": ("ct", "ct", "AccountSummary", "mrpc-ctrader"),
    "TradeLocker": ("tl", "tl", "AccountSummary", "mrpc-tradelocker"),
    "Cloud EA": ("ea", "back", "Account/Terminals", "mrpc-ea"),
}


def generate():
    catalog = json.loads((HERE.parent / "docs-mcp/catalog.json").read_bytes())
    snippets = {}
    for product, (spec, domain, method, prefix) in PRODUCTS.items():
        key = "ApiKey" if spec == "copy" else "APIKey"
        terminal = method == "AccountSummary"
        headers = ["header " + key] + (["header id"] if terminal else [])
        op, = (r for r in catalog if r["product"] == spec and r["verb"] == "GET" and r["path"] == "/" + method)
        if headers not in op["auth"] or op["body"] or not set(op["required"]).issubset(headers):
            raise ValueError(f"Check the API definition for {product}")
        demo = " · Demo only" if spec in ("ct", "tl") else ""
        for scope in SCOPES:
            source = (HERE / "templates" / (scope + ".txt")).read_text(encoding="utf-8")
            comment = "#" if scope in ("python", "ruby", "shellscript") else "//"
            lines = [f"{comment} MetaRPC · {product}{demo} · Read only · HTTP status"]
            for line in source.splitlines():
                if line.startswith("@id "):
                    if not terminal:
                        continue
                    line = line[4:]
                line = line.replace("@url", f"https://{domain}.mrpc.pro/{method}").replace("@key", key)
                lines.append(line)
            # VS Code interprets $ and backslash as snippet syntax.
            snippets[f"MetaRPC {product} · {scope}"] = {
                "scope": scope, "prefix": prefix,
                "description": f"{product}{demo} · GET /{method} · " + " + ".join(h.split()[1] for h in headers),
                "body": [line.replace("\\", "\\\\").replace("$", "\\$") for line in lines]
            }
    return snippets


if __name__ == "__main__":
    path = HERE / "metarpc.code-snippets"
    path.write_bytes((json.dumps(generate(), ensure_ascii=False, indent=2) + "\n").encode())
