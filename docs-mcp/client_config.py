"""Print a local stdio configuration for review. Does not write settings or start a server."""
import argparse
import importlib.metadata
import json
from pathlib import Path
import sys


def config(client: str) -> dict:
    if client not in {"vscode", "portable"}:
        raise ValueError("Choose vscode or portable")
    folder = Path(__file__).resolve().parent
    for name in ("lookup.py", "catalog.json", "sdks.json", "languages.json"):
        if not (folder / name).is_file():
            raise ValueError(f"Missing docs-mcp/{name}")
    # Resolving a venv symlink on Unix would point to the base interpreter.
    entry = {"command": str(Path(sys.executable).absolute()),
             "args": ["-I", str(folder / "lookup.py"), "--stdio"]}
    if client == "vscode":
        entry["type"] = "stdio"
    key = "servers" if client == "vscode" else "mcpServers"
    return {key: {"metarpc-docs": entry}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=["vscode", "portable"])
    args = parser.parse_args()
    try:
        version = importlib.metadata.version("mcp")
        required = Path(__file__).with_name("requirements.txt").read_text(encoding="utf-8").splitlines()
        if f"mcp=={version}" not in required:
            parser.error("Use the Python environment with the pinned docs-mcp requirements.")
        print(json.dumps(config(args.client), indent=2))
    except importlib.metadata.PackageNotFoundError:
        parser.error("Install docs-mcp/requirements.txt with this interpreter first.")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
