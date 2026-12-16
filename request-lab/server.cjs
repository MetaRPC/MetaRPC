// For local preview and browser sandboxes. Only the five public assets are served.
const http = require('node:http');
const { readFileSync } = require('node:fs');
const types = { '/': 'text/html', '/style.css': 'text/css', '/translations.js': 'text/javascript', '/examples.js': 'text/javascript', '/lab.js': 'text/javascript' };
const assets = new Map(Object.entries(types).map(([url, type]) =>
  [url, { type, bytes: readFileSync(__dirname + (url === '/' ? '/index.html' : url)) }]));
http.createServer((req, res) => {
  const path = req.url.split('?')[0];
  const entry = assets.get(path === '/index.html' ? '/' : path);
  if (!entry || !['HEAD', 'GET'].includes(req.method)) return res.writeHead(404).end();
  res.writeHead(200, { 'Content-Type': entry.type + '; charset=utf-8', 'X-Content-Type-Options': 'nosniff' });
  res.end(entry.bytes);
}).listen(Number(process.env.PORT || 3000), '127.0.0.1');
