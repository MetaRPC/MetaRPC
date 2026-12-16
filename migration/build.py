"""Build the read-only migration examples from local MetaRPC OpenAPI snapshots."""
import argparse
import contextlib
import io
import json
from pathlib import Path
import re
import textwrap

ROOT = Path(__file__).resolve().parent
LANGUAGES = json.loads((ROOT.parent / 'docs-mcp/languages.json').read_text('utf-8'))
SDKS = json.loads((ROOT.parent / 'docs-mcp/sdks.json').read_text('utf-8'))
NAMES = {'csharp': 'C#', 'cpp': 'C++', 'node': 'Node.js', 'go': 'Go', 'java': 'Java',
         'python': 'Python', 'rust': 'Rust', 'ruby': 'Ruby'}
PAIRS = [
    ('OpenedOrders', 'OpenedOrders'),
    ('Quote', 'SymbolInfoTick'),
    ('Symbols', 'SymbolList'),
    ('AccountSummary', 'AccountSummary'),
    ('OrdersHistory', 'OrderHistory'),
    ('QuoteHistory/Bars', 'QuoteHistory/Bars'),
]


def fields(document, name):
    op = document['paths']['/' + name]['get']
    query = sorted(p['name'] for p in op['parameters'] if p['in'] == 'query')
    schema = op['responses']['200']['content']['application/json']['schema']
    result = schema['properties']['data']['properties']
    if not all(re.fullmatch(r'[A-Za-z0-9_]+', key) for key in query + list(result)):
        raise ValueError('Review unfamiliar field names before embedding this schema')
    return {'query': query, 'data': sorted(result)}


def snapshot(directory):
    mt4, mt5 = (json.loads((directory / f'{p}.json').read_bytes()) for p in ('mt4', 'mt5'))
    items = [(fields(mt4, left), fields(mt5, right)) for left, right in PAIRS]
    assert 'orderInfos' in items[0][0]['data']
    assert {'openedOrders', 'positionInfos'} <= set(items[0][1]['data'])
    assert 'sortType' in items[0][0]['query'] and 'inputSortMode' in items[0][1]['query']
    return items


def code_cells(items):
    counts = """def count_items(data, field):
    values = data.get(field)
    return len(values) if isinstance(values, list) else None

mt4 = {"orderInfos": [{}]}
mt5 = {"openedOrders": [], "positionInfos": [{}, {}]}
print("MT4  orderInfos   ", count_items(mt4, "orderInfos"))
print("MT5  openedOrders ", count_items(mt5, "openedOrders"))
print("MT5  positionInfos", count_items(mt5, "positionInfos"))
print("MT5  orderInfos   ", count_items(mt5, "orderInfos"))

assert count_items(mt5, "openedOrders") == 0
assert count_items(mt5, "positionInfos") == 2
assert count_items(mt5, "orderInfos") is None
assert count_items({"orderInfos": None}, "orderInfos") is None"""
    table = 'examples = [\n'
    for pair, (a, b) in zip(PAIRS, items):
        table += f'    # GET /{pair[0]}  →  GET /{pair[1]}\n    (\n'
        for row in (a, b):
            table += '        {\n'
            for key, names in row.items():
                table += f'            "{key}": [\n'
                table += textwrap.fill(', '.join(f'"{n}"' for n in names), width=86,
                                       initial_indent=' '*16, subsequent_indent=' '*16,
                                       break_long_words=False) + '\n'
                table += '            ],\n'
            table += '        },\n'
        table += '    ),\n'
    table += ']'
    compare = """case = 1
assert 1 <= case <= len(examples)
left, right = examples[case - 1]
for key in ("query", "data"):
    a, b = set(left[key]), set(right[key])
    for label, group in [("MT4", a - b), ("MT4 & MT5", a & b), ("MT5", b - a)]:
        print(f"{key:5}  {label:9}  {', '.join(sorted(group)) or '—'}")"""
    return counts, table, compare


def sdk_links(platform, lang):
    links = []
    for key, label in NAMES.items():
        repo, preview = SDKS[platform][key]
        suffix = '&platform=mt4#mt4' if platform == 'mt4' else '#request'
        url = (f'https://mrpc.pro/sdks/{key}?lang={lang}&utm_source=github&utm_medium=referral'
               f'&utm_campaign=mt_migration&utm_content={platform}_{key}_{lang}' + suffix)
        links.append(f'[{label}]({url})' + (' (preview)' if preview else ''))
    return ' · '.join(links)


def make(lang, copy, items):
    title, intro, instructions, caution, guide, validate = copy
    notice = LANGUAGES[lang]['notice']
    cells = []
    scope = {}
    def prose(name, text):
        text = re.sub(r'(orderInfos|openedOrders|positionInfos|case|data|error)', r'`\1`', text)
        cells.append(dict(id=name, cell_type='markdown', metadata={}, source=text.splitlines(True)))

    def code(name, value, number):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            if name == 'snapshot':
                scope['examples'] = items
            else:
                exec(value, scope)
        outputs = [dict(output_type='stream', name='stdout', text=out.getvalue().splitlines(True))] if out.getvalue() else []
        cells.append(dict(id=name, cell_type='code', metadata={}, source=value.splitlines(True),
                          outputs=outputs, execution_count=number))

    counts, table, compare = code_cells(items)
    prose('intro', f'# {title}\n\nMetaRPC · GET /OpenedOrders · 2026-12-16 UTC\n\n{notice}\n\n{intro}')
    code('lists', counts, 1)
    prose('missing', caution + ' ' + validate)
    overview = '| # | MT4 GET | MT5 GET |\n|---|---|---|\n' + '\n'.join(
        f'| {i} | /{a} | /{b} |' for i, (a, b) in enumerate(PAIRS, 1))
    prose('pairs', f'## MT4 → MT5\n\n{instructions}\n\n{overview}')
    code('snapshot', table, 2)
    code('compare', compare, 3)
    prose('next', f'## {guide}\n\n**MT4**  {sdk_links("mt4",lang)}\n\n**MT5**  {sdk_links("mt5",lang)}\n\n'
          '[MT4 OpenAPI](https://mrpc.pro/openapi/mt4.json) · [MT5 OpenAPI](https://mrpc.pro/openapi/mt5.json)')
    return dict(nbformat=4, nbformat_minor=5, cells=cells,
                metadata={'kernelspec': {'display_name':'Python 3', 'language':'python','name':'python3'}})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('specs', type=Path)
    items = snapshot(parser.parse_args().specs)
    lines = (ROOT / 'labels.txt').read_text(encoding='utf-8').splitlines()
    assert len(lines) == len(LANGUAGES)
    for line in lines:
        lang, *copy = line.split('|')
        notebook = make(lang, copy, items)
        (ROOT / f'mt4-mt5-{lang}.ipynb').write_bytes((json.dumps(notebook, ensure_ascii=False, indent=1)+'\n').encode())
