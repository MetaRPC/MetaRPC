"""Build the portable Markdown reference from the same local files as lookup.py."""
import argparse
from pathlib import Path

from lookup import LANG, ROWS, SDKS, sdk_guide

TARGET = Path(__file__).resolve().parents[1] / "skills/metarpc-api-reference/references"
NAMES = {"mt4": "MT4", "mt5": "MT5", "copy": "Trade Copier", "ct": "cTrader",
         "tl": "TradeLocker", "ea": "Cloud EA"}
CLIENT = {"csharp": "C#", "cpp": "C++", "python": "Python", "java": "Java",
          "node": "JavaScript / Node.js", "go": "Go", "rust": "Rust", "ruby": "Ruby",
          "curl": "cURL / PowerShell"}


def code(value):
    if any(ch in value for ch in "|`\r\n<>"):
        raise ValueError(f"Review invalid table cell {value!r}")
    return f"`{value}`"


def methods(product):
    yield "# " + NAMES[product] + " REST methods"
    yield ""
    yield f"[OpenAPI](https://mrpc.pro/openapi/{product}.json) · Search by literal path, then match the verb."
    yield ""
    yield "A plus joins fields required together. Each **or** starts an alternative. A dash means no explicit declaration in this column. The inputs column includes required parameters and a required body, where declared."
    yield ""
    yield "| Operation | Authentication | Required inputs |"
    yield "| --- | --- | --- |"
    for row in ROWS:
        if row["product"] != product:
            continue
        op = code(row["verb"] + " " + row["path"])
        auth = " **or** ".join(" + ".join(map(code, group)) or "anonymous option"
                             for group in row["auth"] or []) or "—"
        inputs = list(row["required"])
        if row["body"]:
            inputs.append("body")
        yield f"| {op} | {auth} | {', '.join(map(code, inputs)) or '—'} |"


def directory():
    yield "# MetaRPC SDK directory"
    yield ""
    yield "cTrader and TradeLocker are demo-only in this catalog. Cloud EA has a [setup guide](https://mrpc.pro/start/ea) and no standalone SDK listed here."
    yield ""
    yield "MT4 links open the matching installation instructions. For an MT4 REST sample select MT4 in the request panel and check the host before copying the code."
    yield ""
    yield "For a localized example replace only the value of `lang` with one of these codes."
    yield ""
    yield " · ".join(f"{info['language']} `{k}`" for k, info in LANG.items())
    yield ""
    yield "| Product | Client | Getting started | SDK |"
    yield "| --- | --- | --- | --- |"
    for product, clients in SDKS.items():
        for key in clients:
            item = sdk_guide(product, key)
            name = CLIENT[key] + (" (preview)" if item["preview"] else "")
            if product in ("ct", "tl"):
                path = "api?lang=en#sdk-directory"
                label = "Directory"
            elif product == "mt4":
                path = f"sdks/{key}?lang=en&platform=mt4#mt4"
                label = "Install MT4"
            else:
                fragment = "copier" if product == "copy" else "request"
                path = f"sdks/{key}?lang=en#{fragment}"
                label = "Example"
            links = f"[Source]({item['source']}) · [Docs]({item['docs']})"
            yield f"| {NAMES[product]} | {name} | [{label}](https://mrpc.pro/{path}) | {links} |"


def render():
    if {r["product"] for r in ROWS} != NAMES.keys():
        raise ValueError("Check product coverage")
    for key in NAMES:
        yield key + ".md", "\n".join(methods(key)) + "\n"
    yield "sdks.md", "\n".join(directory()) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        TARGET.mkdir(parents=True, exist_ok=True)
    for name, text in render():
        file = TARGET / name
        if args.check:
            if not file.exists() or file.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Reference needs regeneration: {name}")
        else:
            file.write_text(text, encoding="utf-8", newline="\n")
