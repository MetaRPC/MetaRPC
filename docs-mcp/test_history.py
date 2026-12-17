"""Check the four documentation lookups used in the Claude Code history guide."""
import asyncio
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent
CASES = (
    ("mt4", "OrdersHistory", "header APIKey", "header id"),
    ("mt5", "DealsHistory", "header APIKey", "header id"),
    ("copy", "TradeLogs", "header ApiKey", "query copierId"),
    ("copy", "Logs", "header ApiKey", "query id"),
)


async def check():
    languages = json.loads((HERE / "languages.json").read_text("utf8"))
    config = json.loads(subprocess.check_output(
        [sys.executable, "-I", str(HERE / "client_config.py"), "portable"]
    ))
    entry = config["mcpServers"]["metarpc-docs"]
    if entry != {"command": sys.executable, "args": ["-I", str(HERE / "lookup.py"), "--stdio"]}:
        raise ValueError("Unexpected server configuration")
    count = 0
    with tempfile.TemporaryDirectory() as work:
        async with stdio_client(StdioServerParameters(**entry, cwd=work)) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                for lang in languages:
                    for product, method, auth, field in CASES:
                        args = {"name": method, "product": product, "lang": lang}
                        reply = await session.call_tool("lookup_method", args)
                        if reply.isError:
                            raise ValueError(f"{lang} {method} lookup failed")
                        row = reply.structuredContent["results"][0]
                        if (row["product"] != product or row["path"] != "/" + method
                                or row["verb"] != "GET" or field not in row["required"]
                                or not any(auth in option for option in row["auth"])):
                            raise ValueError(f"{lang} {method} definition changed")
                        count += 1
                        if lang == "en":
                            print(product, row["verb"], row["path"], auth, field, sep=" | ")
    print(f"Checked {count} local lookups in {len(languages)} languages.")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(check(), timeout=60))
