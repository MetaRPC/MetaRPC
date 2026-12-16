"""Verify the printed examples using a real local MCP client and no trading credentials."""
import asyncio
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import lookup


async def check():
    with tempfile.TemporaryDirectory(prefix="MCP docs ") as scratch:
        for style, key in (("vscode", "servers"), ("portable", "mcpServers")):
            output = subprocess.check_output(
                [sys.executable, "-I", str(lookup.HERE / "client_config.py"), style],
                cwd=scratch,
            )
            data = json.loads(output)
            assert list(data) == [key] and list(data[key]) == ["metarpc-docs"]
            entry = data[key]["metarpc-docs"]
            if style == "vscode":
                assert entry.pop("type") == "stdio"
            assert entry == {"command": sys.executable,
                             "args": ["-I", str(lookup.HERE / "lookup.py"), "--stdio"]}
            assert not list(Path(scratch).iterdir())
            server = StdioServerParameters(**entry, cwd=scratch)
            async with stdio_client(server) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    for lang in lookup.LANG:
                        for product, method in (("mt4", "Quote"), ("mt5", "SymbolInfoTick")):
                            args = dict(name=method, product=product, lang=lang)
                            result = await session.call_tool("lookup_method", args)
                            assert not result.isError and result.structuredContent == lookup.lookup_method(**args)
                            assert result.structuredContent["total"] > 0
                        args = dict(product="copy", client="curl", lang=lang)
                        result = await session.call_tool("sdk_guide", args)
                        assert not result.isError and result.structuredContent == lookup.sdk_guide(**args)
    print("Both configurations passed 96 calls across 16 languages.")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(check(), timeout=60))
