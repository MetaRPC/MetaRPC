"""Regenerate the metadata snapshot from six local public OpenAPI JSON files."""
import argparse
import json
from pathlib import Path

PRODUCTS = ("mt4", "mt5", "copy", "ct", "tl", "ea")
VERBS = {"get", "post", "put", "patch", "delete", "head", "options", "trace"}


def security(spec, method):
    schemes = spec["components"]["securitySchemes"]
    rules = method.get("security", spec.get("security"))
    if rules is None:
        return None

    def label(key):
        item = schemes[key]
        if item["type"] == "http" and item["scheme"] == "bearer":
            return "header Authorization (Bearer)"
        if item["type"] != "apiKey":
            raise ValueError(f"Unrecognized scheme {key}")
        return item["in"] + " " + item["name"]

    # OR between lists, AND within each list, as in the specification.
    return [[label(key) for key in option] for option in rules]


def extract(directory):
    rows = []
    for product in PRODUCTS:
        spec = json.loads((directory / f"{product}.json").read_bytes())
        for path, block in spec["paths"].items():
            if "$ref" in block:
                raise ValueError("Resolve referenced path items before generating")
            for verb in sorted(VERBS.intersection(block)):
                method = block[verb]
                params = block.get("parameters", []) + method.get("parameters", [])
                required = {(p["in"] + " " + p["name"]): p.get("required", False) for p in params}
                body = method.get("requestBody", {})
                if "$ref" in body:
                    raise ValueError("Resolve referenced request bodies before generating")
                rows.append(dict(product=product, verb=verb.upper(), path=path,
                                 auth=security(spec, method),
                                 required=sorted(k for k, v in required.items() if v),
                                 body=bool(body.get("required"))))
    return sorted(rows, key=lambda x: (x["path"], x["verb"], x["product"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    target = Path(__file__).with_name("catalog.json")
    target.write_text("[\n" + ",\n".join(json.dumps(r) for r in extract(args.directory)) + "\n]\n",
                      encoding="utf-8")
