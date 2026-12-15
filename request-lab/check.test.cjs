const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const { products, check, target } = require('./lab.js');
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
      assert.ok(result.code.startsWith('curl --max-time 15 -sS "https://'));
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
