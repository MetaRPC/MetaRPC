// Build the documentation-only plugin using the same tables and examples as the lab.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const root = path.dirname(__dirname);
const {products,example} = require('../request-lab/lab.js');
const src = fs.readFileSync(path.join(root,'request-lab/examples.js'),'utf8').trim();
const templates = JSON.parse(src.slice('const templates = '.length,-1));
const out = path.join(root,'plugins/metarpc/skills/metarpc-request-review/references');
const source = path.join(root,'skills/metarpc-api-reference/references');
const rows = JSON.parse(fs.readFileSync(path.join(__dirname,'catalog.json'),'utf8'));
const build = new Map();
for (const name of ['sdks', ...products.map(p => p.spec)]) {
  const file = name + '.md';
  build.set(file,fs.readFileSync(path.join(source,file),'utf8').replaceAll('\r\n','\n'));
}
for (const [lang,template] of Object.entries(templates)) {
  const lines = ['# ' + template.label + ' · MetaRPC HTTP examples', '',
    'Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.', ''];
  for (const p of products) {
    const row = rows.find(r => r.product === p.spec && r.path === p.path && r.verb === 'GET');
    const headers = ['header ' + p.key, ...(p.needsId ? ['header id'] : [])];
    if (!row || row.body || !row.auth?.some(set => set.length === headers.length &&
      set.every(x => headers.includes(x))) || row.required.some(x => !headers.includes(x))) {
      throw Error('Review contract for ' + p.label);
    }
    const code = example(p,template.body);
    if (!code.includes(p.url) || code.includes('MRPC_TERMINAL_ID') !== p.needsId ||
        /@(key|url|id)\b/.test(code) || !code.includes('MRPC_API_KEY')) throw Error(lang + ' ' + p.label);
    lines.push('## ' + p.label + ' · GET ' + p.path, '', '```' + (lang === 'shellscript' ? 'bash' : lang), code.trimEnd(), '```', '');
  }
  build.set('example-' + lang + '.md',lines.join('\n'));
}
if (process.argv.includes('--check')) {
  for (const [file,content] of build) {
    if (fs.readFileSync(path.join(out,file),'utf8').replaceAll('\r\n','\n') !== content)
      throw Error('Regenerate ' + file);
  }
  if (fs.readdirSync(out).length !== build.size) throw Error('Unexpected packaged reference');
} else {
  fs.mkdirSync(out,{recursive:true});
  for (const [file,content] of build) fs.writeFileSync(path.join(out,file),content);
}
console.log(rows.length + ' operations, ' + products.length * Object.keys(templates).length + ' read examples');
