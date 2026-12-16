"""Build the MetaRPC offline API references using only Python 3.11+ and local metadata."""
import gzip
from html import escape
import io
import json
from pathlib import Path
import plistlib
import sqlite3
import tarfile
import tempfile
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent
CATALOG = HERE.parent / "docs-mcp"
VERSION = "2026.12.16"
BASE = "https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/"
LABELS = json.loads((HERE / "labels.json").read_bytes())
LANGUAGES = json.loads((CATALOG / "languages.json").read_bytes())
OPERATIONS = json.loads((CATALOG / "catalog.json").read_bytes())
CLIENTS = json.loads((CATALOG / "sdks.json").read_bytes())
DETAILS = json.loads((HERE / "details.json").read_bytes())
PRODUCT = {"mt5": "MT5", "mt4": "MT4", "copy": "Trade Copier", "ct": "cTrader",
           "tl": "TradeLocker", "ea": "Cloud EA"}
SDK = {"csharp": "C#", "cpp": "C++", "python": "Python", "java": "Java",
       "node": "Node.js", "go": "Go", "ruby": "Ruby", "rust": "Rust", "curl": "cURL"}
GUIDES = {"mt5": "/tutorials/console/workflow", "mt4": "/tutorials/console/mt4-workflow",
          "copy": "/start/copier", "ea": "/start/ea", "ct": "/api", "tl": "/api"}


def code(value):
    return '<code dir="ltr">' + escape(value) + '</code>'


def anchor(url, title):
    return f'<a href="{escape(url, quote=True)}">{escape(title)}</a>'


def archive(name, entries):
    with (HERE / (name + ".tgz")).open("wb") as file:
        with gzip.GzipFile(filename="", fileobj=file, mode="wb", mtime=0) as stream:
            with tarfile.open(fileobj=stream, mode="w", format=tarfile.USTAR_FORMAT) as tar:
                for key in sorted(entries):
                    info = tarfile.TarInfo(name + ".docset/" + key)
                    info.size = len(entries[key])
                    info.mode = 0o644
                    tar.addfile(info, io.BytesIO(entries[key]))
    feed = f'<?xml version="1.0" encoding="UTF-8"?>\n<entry><version>{VERSION}</version><url>{BASE}{name}.tgz</url></entry>\n'
    (HERE / (name + ".xml")).write_bytes(feed.encode())


def build(lang):
    t = LABELS[lang]
    name = "MetaRPC_" + lang
    direction = "rtl" if lang in ("ar", "ur") else "ltr"
    entries = {}
    index = []
    docs = "Contents/Resources/Documents/"
    entries[docs + "style.css"] = (HERE / "style.css").read_bytes()
    entries["Contents/Info.plist"] = plistlib.dumps({
        "CFBundleIdentifier": "pro.mrpc.docset." + lang,
        "CFBundleName": "MetaRPC " + LANGUAGES[lang]["language"],
        "DocSetPlatformFamily": "mrpc" + lang,
        "isDashDocset": True, "dashIndexFilePath": "index.html",
    })

    def publish(path, title, main):
        assert docs + path not in entries
        header = anchor("index.html", "MetaRPC · " + t["all"])
        html = f"""<!doctype html><html lang="{lang}" dir="{direction}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'">
<title>{escape(title)} · MetaRPC</title><link rel="stylesheet" href="style.css"></head>
<body><header>{header}<span dir="ltr">{VERSION}</span></header>
<main><h1>{escape(title)}</h1>{main}</main>
<footer><small>{escape(LANGUAGES[lang]['notice'])}</small></footer></body></html>"""
        entries[docs + path] = html.encode()

    def site(path, content, fragment="", mt4=False):
        fields = {"lang": lang, "utm_source": "docset", "utm_medium": "referral",
                  "utm_campaign": "offline_reference", "utm_content": content + "_" + lang}
        if mt4:
            fields["platform"] = "mt4"
        return "https://mrpc.pro" + path + "?" + urlencode(fields) + fragment

    def online(k):
        fragment = "#sdk-directory" if k in ("ct", "tl") else ""
        return '<h2>' + t["online"] + '</h2><nav>' + anchor(site(GUIDES[k], k, fragment), PRODUCT[k]) + \
               anchor("https://mrpc.pro/openapi/" + k + ".json", "OpenAPI ↗") + '</nav>'

    def sdk_list(k):
        buttons = [anchor(f"{k}-{key}.html", SDK[key]) for key in CLIENTS.get(k, {})]
        return '<h2>SDK</h2><nav dir="ltr">' + "".join(buttons) + "</nav>" if buttons else ""

    def row(label, value):
        return "<dt>" + t[label] + "</dt><dd>" + value + "</dd>"

    nav = '<nav dir="ltr">' + "".join(anchor(k + ".html", v) for k, v in PRODUCT.items()) + "</nav>"
    methods = []
    for i, op in enumerate(OPERATIONS):
        k, verb, path = op["product"], op["verb"], op["path"]
        title = f"{verb} {path} · {PRODUCT[k]}"
        file = f"{k}-{i:03}.html"
        methods.append((k, verb, path, title, file))
        index.append((title, "Method", file))
    for op, (k, verb, path, title, file) in zip(OPERATIONS, methods):
        others, responses = DETAILS[f"{k} {verb} {path}"]
        auth = " | ".join(" + ".join(group) or "∅" for group in (op["auth"] or [])) or "∅"
        fields = row("auth", code(auth)) + row("required", code(", ".join(op["required"]) or "—"))
        if others:
            fields += row("other", code(", ".join(others)))
        fields += row("body", t["yes" if op["body"] else "unspecified"])
        fields += row("replies", code(", ".join(responses) or "—"))
        related = [anchor(p, label) for _, _, endpoint, label, p in methods if endpoint == path and p != file]
        main = anchor(k + ".html", PRODUCT[k]) + "<dl>" + fields + "</dl>"
        main += "<p>" + escape(t["legend"]) + "</p><p>" + t["note"] + "</p>"
        if related:
            main += "<h2>" + t["related"] + '</h2><nav dir="ltr">' + "".join(related) + "</nav>"
        publish(file, title, main + sdk_list(k) + online(k))

    home = nav + "<p>" + escape(t["note"]) + "</p>"
    for k, product in PRODUCT.items():
        rows = [anchor(p, f"{verb} {path}") for pk, verb, path, _, p in methods if pk == k]
        title = f"{product} · {len(rows)}"
        demo = "<p>" + t["demo"] + "</p>" if k in ("ct", "tl") else ""
        home += "<h2>" + anchor(k + ".html", title) + "</h2>" + demo + sdk_list(k)
        listing = '<ul dir="ltr">' + "".join("<li>" + r + "</li>" for r in rows) + "</ul>"
        publish(k + ".html", title, nav + demo + sdk_list(k) + online(k) + listing)
        index.append((product, "Guide", k + ".html"))
        for key, (repo, preview) in CLIENTS.get(k, {}).items():
            file = k + "-" + key + ".html"
            client = SDK[key] + " · " + product
            content = k + "_" + key
            if k in ("ct", "tl"):
                destination = site("/api", content, "#sdk-directory")
            else:
                destination = site("/sdks/" + key, content, "#copier" if k == "copy" else "#" + k, k == "mt4")
            refs = anchor(destination, t["examples"] + " ↗") + anchor("https://metarpc.github.io/" + repo + "/", repo + " ↗")
            refs += anchor("https://github.com/MetaRPC/" + repo, "GitHub ↗")
            intro = "<p>" + t["preview"] + "</p>" if preview else ""
            body = intro + demo + anchor(k + ".html", product + " · " + t["all"])
            body += "<h2>" + t["online"] + "</h2><nav>" + refs + "</nav>"
            publish(file, client, body + "<h2>" + t["title"] + "</h2>" + listing)
            index.append((client, "Guide", file))
    publish("index.html", t["title"], home)
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "docSet.dsidx"
        db = sqlite3.connect(path)
        try:
            db.execute("CREATE TABLE searchIndex(id INTEGER PRIMARY KEY, name TEXT, type TEXT, path TEXT)")
            db.execute("CREATE UNIQUE INDEX anchor ON searchIndex(name, type, path)")
            db.executemany("INSERT INTO searchIndex(name,type,path) VALUES(?,?,?)", index)
            db.commit()
        finally:
            db.close()
        entries["Contents/Resources/docSet.dsidx"] = path.read_bytes()
    archive(name, entries)


if __name__ == "__main__":
    for locale in LABELS:
        build(locale)
    print(f"{len(LABELS)} languages, {len(OPERATIONS)} methods, {sum(map(len, CLIENTS.values()))} SDK entries")
