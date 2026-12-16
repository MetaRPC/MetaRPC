// Local exercise only. Nothing here sends a request or accepts credentials.
const products = [
  ['mt5', 'MT5', 'mt5', '/AccountSummary', '/tutorials/console/workflow', 'sdks-mt5'],
  ['mt4', 'MT4', 'mt4', '/AccountSummary', '/tutorials/console/mt4-workflow', 'sdks-mt4'],
  ['copy', 'Trade Copier', 'copy', '/CopiersByApiKey', '/start/copier', 'sdks-copier'],
  ['ct', 'cTrader', 'ct', '/AccountSummary', '/start/api', ''],
  ['tl', 'TradeLocker', 'tl', '/AccountSummary', '/start/api', ''],
  ['ea', 'Cloud EA', 'back', '/Account/Terminals', '/start/ea', '']
].map(([spec, label, host, path, guide, anchor]) => ({
  spec, label, guide, anchor, path, url: 'https://' + host + '.mrpc.pro' + path,
  key: spec === 'copy' ? 'ApiKey' : 'APIKey',
  needsId: path === '/AccountSummary'
}));

function check(api, key, id) {
  const missing = [];
  if (!key) missing.push(api.key);
  if (!id && api.needsId) missing.push('id');
  const extra = id && !api.needsId;
  const lines = ['GET ' + api.url];
  if (key) lines.push(api.key + ': MRPC_API_KEY');
  if (id) lines.push('id: MRPC_TERMINAL_ID');
  return { missing, extra, ok: !missing.length && !extra, code: lines.join('\n') };
}

function example(api, template) {
  return template.split('\n').filter(line => api.needsId || !line.startsWith('@id '))
    .map(line => line.replace(/^@id /, '').replaceAll('@url', api.url).replaceAll('@key', api.key))
    .join('\n');
}

// LiveCodes sets data-lab on <html>. Local previews use ?product=mt4&lang=es.
function start(languages, attr, query, browser) {
  const [product, locale] = (attr || '').split('-');
  const pref = browser.split('-')[0];
  const params = new URLSearchParams(query);
  const api = products.find(p => p.spec === (params.get('product') || product)) || products[0];
  const lang = [params.get('lang'), locale, pref, 'en'].find(l => Object.hasOwn(languages, l));
  return { api, lang };
}

function target(api, lang, action, channel = 'request_lab', syntax = '') {
  if (action === 'spec') return 'https://mrpc.pro/openapi/' + api.spec + '.json';
  const page = action === 'guide' ? api.guide : '/api';
  return 'https://mrpc.pro' + page + '?lang=' + lang
    + '&utm_source=' + channel + '&utm_medium=referral&utm_campaign=api_header_lab&utm_content='
    + api.spec + '_' + action + '_' + lang + (syntax ? '_' + syntax : '') + (action === 'sdk' && api.anchor ? '#' + api.anchor : '');
}

if (typeof module !== 'undefined') module.exports = { products, check, target, example, start };
if (typeof document !== 'undefined') {
  const el = id => document.getElementById(id);
  const lang = el('lang');
  const key = el('key');
  const id = el('terminal');
  const names = new Intl.DisplayNames(['en'], { type: 'language' });
  for (const code of Object.keys(copy)) {
    const name = new Intl.DisplayNames([code], { type: 'language' }).of(code);
    lang.add(new Option(name || names.of(code), code));
  }
  const syntax = el('syntax');
  for (const [value, item] of Object.entries(templates)) syntax.add(new Option(item.label, value));
  const initial = start(copy, document.documentElement.dataset.lab, location.search, navigator.language);
  const channel = document.querySelector('[data-livecodes-lab]') ? 'livecodes' : 'request_lab';
  lang.value = initial.lang;
  let api = initial.api;
  if (channel === 'livecodes') {
    id.checked = api.needsId;
    const preset = document.documentElement.dataset.lab?.split('-')[2];
    if (Object.hasOwn(templates, preset)) syntax.value = preset;
  }
  const buttons = products.map(item => {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = item.label;
    b.dir = 'ltr';
    b.onclick = () => { api = item; render(); };
    el('providers').append(b);
    return b;
  });
  function render() {
    const l = copy[lang.value];
    document.documentElement.lang = lang.value;
    document.documentElement.dir = ['ar', 'ur'].includes(lang.value) ? 'rtl' : 'ltr';
    lang.setAttribute('aria-label', l['nav.language']);
    el('question').textContent = l.title;
    el('mode').textContent = l['sdk.read'];
    el('intro').textContent = l.intro + (['ct', 'tl'].includes(api.spec) ? ' ' + l.demoOnly : '');
    el('route').textContent = api.path;
    el('keyName').textContent = api.key;
    el('providers').setAttribute('role', 'group');
    el('providers').setAttribute('aria-label', l['tools.platform']);
    buttons.forEach((b, n) => b.setAttribute('aria-pressed', String(products[n] === api)));
    const state = check(api, key.checked, id.checked);
    const notes = [];
    if (!key.checked) notes.push(l['sdk.keyError']);
    if (state.missing.includes('id')) notes.push(l['sdk.idError']);
    const status = el('result');
    status.classList.toggle('ok', state.ok);
    status.textContent = state.ok ? '✓ ' + l.ok : [
      state.missing.length ? l.missing + ' · ' + state.missing.join(' + ') : '',
      state.extra ? l.extra + ' · id' : '', ...notes
    ].filter(Boolean).join(' · ');
    syntax.setAttribute('aria-label', l['sdk.choose']);
    syntax.disabled = !state.ok;
    el('cmd').textContent = state.ok ? example(api, templates[syntax.value].body) : state.code;
    el('cmd').scrollTop = 0;
    el('runNote').textContent = l.localRun;
    el('runNote').hidden = !state.ok;
    el('course').hidden = api.spec !== 'mt5' && !(api.spec === 'mt4' && lang.value === 'en');
    if (el('course').hidden) el('course').removeAttribute('href');
    else el('course').href = 'https://www.youtube.com/playlist?list=' + l.courseId;
    el('copyCmd').disabled = !state.ok;
    el('copyCmd').textContent = l['code.copy'];
    el('answer').textContent = l.reveal;
    el('answer').hidden = state.ok;
    el('guide').textContent = l.guide + ' ↗';
    el('sdk').textContent = (!api.anchor ? 'REST API' : l['sdk.choose']) + ' ↗';
    for (const name of ['guide', 'sdk', 'spec']) el(name).href = target(api, lang.value, name, channel, state.ok ? syntax.value : '');
  }
  el('answer').onclick = () => { key.checked = true; id.checked = api.needsId; render(); syntax.focus(); };
  el('copyCmd').onclick = async () => {
    const command = el('cmd');
    try {
      await navigator.clipboard.writeText(command.textContent);
      el('copyCmd').textContent = copy[lang.value]['code.copied'];
    } catch {
      const selection = window.getSelection();
      selection.selectAllChildren(command);
      command.focus();
    }
  };
  syntax.onchange = lang.onchange = key.onchange = id.onchange = render;
  render();
}
