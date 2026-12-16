const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const { products, check, target, example, start } = require('./lab.js');
const languages = JSON.parse(fs.readFileSync(__dirname + '/translations.js', 'utf8').trim().slice('const copy = '.length, -1));

test('six read routes, all four header combinations', () => {
  assert.equal(new Set(products.map(api => api.spec)).size, 6);
  for (const api of products) {
    const expectsId = ['mt4','mt5','ct','tl'].includes(api.spec);
    for (const k of [true, false]) for (const id of [true, false]) {
      const result = check(api, k, id);
      assert.equal(result.ok, k && id === expectsId);
      assert.equal(result.code.includes('MRPC_API_KEY'), k);
      assert.equal(result.code.includes('MRPC_TERMINAL_ID'), id);
      assert.equal(result.extra, id && !expectsId);
      assert.ok(result.code.startsWith('GET https://'));
      assert.ok(!result.code.includes('--location'));
    }
  }
});
test('all guides, documentation and spec URLs stay on mrpc.pro', () => {
  assert.equal(Object.keys(languages).length,16);
  for (const [lang, text] of Object.entries(languages)) {
    assert.deepEqual(Object.keys(text), Object.keys(languages.en));
    assert.ok(Object.values(text).every(v=>v.trim().length));
    for (const api of products) for (const action of ['guide','sdk','spec']) {
      const u = new URL(target(api, lang, action));
      assert.equal(u.origin, 'https://mrpc.pro');
      if (action === 'spec') assert.equal(u.pathname, '/openapi/' + api.spec + '.json');
      else {
        assert.equal(u.searchParams.get('lang'),lang);
        assert.equal(u.searchParams.get('utm_campaign'),'api_header_lab');
        assert.equal(u.searchParams.get('utm_content'),api.spec + '_' + action + '_' + lang);
      }
    }
  }
});

const build = require('./build.cjs');
const assets = build();
const templates = JSON.parse(assets['examples.js'].trim().slice('const templates = '.length, -1));

test('generated offline files and LiveCodes project match the checked-in source', () => {
  for (const [file, text] of Object.entries(assets))
    assert.equal(fs.readFileSync(__dirname + '/' + file, 'utf8').replaceAll('\r\n', '\n'), text);
  const config = JSON.parse(assets['livecodes.json']);
  assert.match(config.markup.content, /data-livecodes-lab/);
  assert.doesNotMatch(config.markup.content, /<(script|link|iframe|form)\b/i);
  assert.equal(new Set(Object.values(languages).map(l => l.courseId)).size, 16);
});

test('all 54 local programs match the tested editor snippets', () => {
  const snippets = JSON.parse(fs.readFileSync(__dirname + '/../editor/metarpc.code-snippets', 'utf8'));
  assert.equal(Object.keys(templates).length, 9);
  for (const api of products) for (const [scope, t] of Object.entries(templates)) {
    const source = example(api, t.body);
    const snippet = snippets['MetaRPC ' + api.label + ' · ' + scope];
    assert.equal(source.replaceAll('\\', '\\\\').replaceAll('$', '\\$$'), snippet.body.slice(1).join('\n'));
    assert.equal(source.includes('MRPC_TERMINAL_ID'), api.needsId);
    assert.ok(source.includes(api.url) && source.includes('MRPC_API_KEY'));
    assert.doesNotMatch(source, /@(url|key|id)/);
  }
});

test('localized launch options, fallbacks and attributed destinations', () => {
  for (const api of products) for (const lang of Object.keys(languages)) {
    assert.deepEqual(start(languages, api.spec + '-' + lang, '', 'en-US'), { api, lang });
    assert.deepEqual(start(languages, null, '?product=' + api.spec + '&lang=' + lang, 'en'), { api, lang });
    for (const scope of Object.keys(templates)) {
      for (const action of ['sdk', 'guide']) {
        const link = new URL(target(api, lang, action, 'livecodes', scope));
        assert.equal(link.searchParams.get('utm_source'), 'livecodes');
        assert.equal(link.searchParams.get('utm_content'), [api.spec, action, lang, scope].join('_'));
        assert.equal(link.hash, action === 'sdk' && api.anchor ? '#' + api.anchor : '');
      }
    }
  }
  assert.deepEqual(start(languages, '', '?product=other&lang=__proto__', 'ko-KR'), { api: products[0], lang: 'ko' });
  assert.equal(start(languages, 'copy', '', 'de').lang, 'en');
});
