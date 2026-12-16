"""Verify the archive structure and offline search index without a network connection."""
from html.parser import HTMLParser
import plistlib
import sqlite3
import tarfile
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit, parse_qs

from make import HERE, LABELS, OPERATIONS, CLIENTS, BASE, VERSION, PRODUCT


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.lang = None

    def handle_starttag(self, tag, attrs):
        assert tag not in {"script", "iframe", "form", "object", "img"}
        attr = dict(attrs)
        if tag == "html":
            self.lang = attr["lang"]
        if tag == "a":
            self.links.append(attr["href"])
        if tag == "link":
            assert attr["href"] == "style.css"


def verify(lang):
    name = "MetaRPC_" + lang
    feed = ET.parse(HERE / (name + ".xml"))
    assert feed.findtext("url") == BASE + name + ".tgz"
    assert feed.findtext("version") == VERSION
    prefix = name + ".docset/Contents/"
    files = {}
    with tarfile.open(HERE / (name + ".tgz"), "r:gz") as tgz:
        for item in tgz:
            assert item.isfile() and item.name.startswith(prefix)
            assert ".." not in item.name and "\\" not in item.name
            key = item.name[len(prefix):]
            assert key not in files
            files[key] = tgz.extractfile(item).read()
    assert plistlib.loads(files["Info.plist"])["dashIndexFilePath"] == "index.html"
    db = sqlite3.connect(":memory:")
    db.deserialize(files["Resources/docSet.dsidx"])
    assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    index = db.execute("SELECT name,type,path FROM searchIndex").fetchall()
    db.close()
    assert len(index) == len(set(item[2] for item in index))
    assert sum(kind == "Method" for _, kind, _ in index) == len(OPERATIONS)
    assert sum(kind == "Guide" for _, kind, _ in index) == len(PRODUCT) + sum(map(len, CLIENTS.values()))
    docs = {k.split("/")[-1]: v.decode() for k, v in files.items() if k.startswith("Resources/Documents/")}
    assert set(docs) == {"index.html", "style.css"} | {path for _, _, path in index}
    destinations = set()
    for path, page in docs.items():
        if not path.endswith(".html"):
            continue
        parser = Links()
        parser.feed(page)
        assert parser.lang == lang
        assert parser.links
        for href in parser.links:
            if href in docs:
                continue
            url = urlsplit(href)
            assert url.scheme == "https"
            assert url.netloc in ("mrpc.pro", "github.com", "metarpc.github.io")
            if url.netloc == "mrpc.pro" and not url.path.startswith("/openapi/"):
                tags = parse_qs(url.query)
                assert tags["utm_source"] == ["docset"] and tags["utm_medium"] == ["referral"]
                assert tags["lang"] == [lang] and tags["utm_campaign"] == ["offline_reference"]
                destinations.add(href)
    for i, method in enumerate(OPERATIONS):
        k = method["product"]
        page = docs[f"{k}-{i:03}.html"]
        for field in method["required"] + [f for group in method["auth"] or [] for f in group]:
            assert field in page
    summaries = [path for title, _, path in index if title.startswith("GET /AccountSummary · ")]
    assert len(summaries) == 5
    for path in summaries:
        assert all(other in docs[path] for other in summaries if other != path)
    assert len(destinations) == len(PRODUCT) + sum(map(len, CLIENTS.values()))
    return len(index)


if __name__ == "__main__":
    print(sum(verify(lang) for lang in LABELS), "searchable entries checked")
