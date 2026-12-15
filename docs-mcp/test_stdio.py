"""Run with the optional MCP dependency installed."""
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import lookup as m


async def test_server():
    server = StdioServerParameters(command=sys.executable,
                                   args=["-I", str(m.HERE / "lookup.py"), "--stdio"])
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            assert {t.name for t in tools} == {"lookup_method", "sdk_guide"}
            assert all(t.annotations.readOnlyHint and not t.annotations.openWorldHint for t in tools)
            for lang in m.LANG:
                for key, name, sdk in (("mt4", "Quote", "go"), ("mt5", "SymbolInfoTick", "cpp"),
                                       ("copy", "CopiersByApiKey", "curl"), ("ea", "Account/Terminals", "csharp"),
                                       ("ct", "AccountSummary", "rust"), ("tl", "AccountSummary", "ruby")):
                    method = await session.call_tool("lookup_method", {"name": name, "product": key, "lang": lang})
                    assert not method.isError and method.structuredContent == m.lookup_method(name, key, lang)
                    link = await session.call_tool("sdk_guide", {"client": sdk, "product": key, "lang": lang})
                    assert not link.isError and link.structuredContent == m.sdk_guide(key, sdk, lang)
            bad = await session.call_tool("lookup_method", {"name": "/AccountSummary?id=example"})
            assert bad.isError
            print("Passed 192 local MCP calls and one rejection")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(test_server(), timeout=45))
