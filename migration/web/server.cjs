// A single static sample. No API connection or filesystem routing.
const html = require('node:fs').readFileSync(require('node:path').join(__dirname, 'index.html'));
require('node:http').createServer((req, res) => {
  if (req.method !== 'GET' || !['/', '/index.html'].includes(req.url.split('?')[0])) {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, {'Content-Type': 'text/html; charset=utf-8'}).end(html);
}).listen(3000, '127.0.0.1', () => console.log('Open http://127.0.0.1:3000/'));
