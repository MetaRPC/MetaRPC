"""Read local MetaRPC documentation. No account access or network client."""
import argparse
import json
from pathlib import Path
import re
from typing import Any, Literal
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent
ROWS = json.loads((HERE / "catalog.json").read_bytes())
SDKS = json.loads((HERE / "sdks.json").read_bytes())
LANG = json.loads((HERE / "languages.json").read_bytes())
START = {"mt4": "/tutorials/console/mt4-workflow", "mt5": "/tutorials/console/workflow",
         "ct": "/api", "tl": "/api", "copy": "/start/copier", "ea": "/start/ea"}
Product = Literal["mt4", "mt5", "copy", "ct", "tl", "ea"]
Locale = Literal["en", "es", "pt", "fr", "ru", "zh", "ja", "ko", "vi", "id",
                 "th", "tr", "ar", "hi", "bn", "ur"]
Client = Literal["csharp", "cpp", "go", "java", "node", "python", "ruby", "rust", "curl"]


def guide(path, lang, label, fragment="", **extra):
    if lang not in LANG:
        raise ValueError("Unsupported guide language")
    params = dict(lang=lang, **extra, utm_source="metarpc_docs", utm_medium="referral",
                  utm_campaign="docs_lookup", utm_content=f"{label}_{lang}")
    return "https://mrpc.pro" + path + "?" + urlencode(params) + fragment


def sdk_guide(product: Product, client: Client, lang: Locale = "en") -> dict[str, Any]:
    """Find a specific SDK, its docs and its localized setup page. copy = Trade Copier,
    ct = cTrader, tl = TradeLocker. Cloud EA has a guide only. curl is copier only."""
    if product not in START or lang not in LANG:
        raise ValueError("Unsupported product or language")
    choices = SDKS.get(product, {})
    if client not in choices:
        return {"available_clients": sorted(choices),
                "guide": guide(START[product], lang, product)}
    name, preview = choices[client]
    args = {"platform": "mt4"} if product == "mt4" else {}
    label = product + "_" + client
    if product in {"ct", "tl"}:
        link = guide("/api", lang, label, "#sdk-directory")
    else:
        link = guide("/sdks/" + client, lang, label,
                     "#" + ("copier" if product == "copy" else product), **args)
    return {"product": product, "client": client, "preview": preview,
            "demo_only": product in {"ct", "tl"},
            "source": "https://github.com/MetaRPC/" + name,
            "docs": "https://metarpc.github.io/" + name + "/",
            "guide": link}


def lookup_method(name: str, product: Product | None = None,
                  lang: Locale = "en", offset: int = 0) -> dict[str, Any]:
    """Search by public path or name, e.g. AccountSummary, Quote, POST /Connect.
    Use product copy for copier, ct for cTrader, tl for TradeLocker or ea for Cloud EA.
    Never pass credentials, full URLs, query strings or IDs. Only metadata is returned.
    Use next_offset for further pages. GET alone does not establish read-only behavior."""
    if (product is not None and product not in START) or lang not in LANG or offset < 0:
        raise ValueError("Unsupported product, language or offset")
    if not re.fullmatch(r"[a-zA-Z0-9._/{} -]{1,80}", name) or not name.strip(" /"):
        raise ValueError("Provide a public method name only")
    words = name.lower().split()
    verbs = {row["verb"].lower() for row in ROWS}
    matches = [r for r in ROWS if (product is None or product == r["product"])
               and all((w == r["verb"].lower() if w in verbs else w in r["path"].lower()) for w in words)]
    exact = words[-1].strip("/")
    matches.sort(key=lambda r: (r["path"].lower().strip("/") != exact, len(r["path"])))
    page = matches[offset:offset+8]
    refs = {}
    for key in dict.fromkeys(r["product"] for r in page):
        anchor = "#sdk-directory" if key in ("ct", "tl") else ""
        refs[key] = {"openapi": f"https://mrpc.pro/openapi/{key}.json",
                     "guide": guide(START[key], lang, key, anchor)}
    return {"notice": LANG[lang]["notice"], "total": len(matches), "results": page,
            "next_offset": offset+8 if offset+8 < len(matches) else None,
            "legend": "auth lists alternatives. All fields within one alternative go together. "
                      "Empty or null means no declared requirement here. required lists only "
                      "explicitly required parameters. body indicates a required request body. "
                      "Check the live OpenAPI for details. Prefer headers where supported.",
            "references": refs}


def serve():
    from mcp.server.fastmcp import FastMCP
    from mcp.types import ToolAnnotations
    app = FastMCP("MetaRPC docs", instructions="Local reference only. Never request secrets. "
                  "Look up public paths and SDKs. Links are optional user resources.")
    flags = ToolAnnotations(readOnlyHint=True, destructiveHint=False,
                            idempotentHint=True, openWorldHint=False)
    for tool in (lookup_method, sdk_guide):
        app.tool(annotations=flags)(tool)
    app.run(transport="stdio")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--stdio", action="store_true", help="Run the optional MCP server")
    action.add_argument("--method")
    action.add_argument("--sdk", choices=sorted(SDKS["copy"]))
    parser.add_argument("--product", choices=sorted(START))
    parser.add_argument("--lang", choices=sorted(LANG), default="en")
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    if args.stdio:
        serve()
    elif args.sdk and not args.product:
        parser.error("--sdk requires --product")
    else:
        try:
            result = (sdk_guide(args.product, args.sdk, args.lang) if args.sdk else
                      lookup_method(args.method, args.product, args.lang, args.offset))
        except ValueError as exc:
            parser.error(str(exc))
        print(json.dumps(result, indent=2, ensure_ascii=False))
