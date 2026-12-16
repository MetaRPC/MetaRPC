// Generate the offline sources and the single, self-contained LiveCodes project.
const fs = require('node:fs');
const path = require('node:path');
const read = file => fs.readFileSync(path.join(__dirname, file), 'utf8').replaceAll('\r\n', '\n');
const labels = {
  shellscript: 'cURL · Bash', csharp: 'C#', python: 'Python', javascript: 'Node.js',
  go: 'Go', java: 'Java', cpp: 'C++', ruby: 'Ruby', rust: 'Rust'
};
function build() {
  const sources = {};
  for (const [scope, label] of Object.entries(labels)) {
    sources[scope] = { label, body: read('../editor/templates/' + scope + '.txt').trimEnd() };
  }
  const examples = 'const templates = ' + JSON.stringify(sources, null, 2) + ';\n';
  const markup = read('index.html').split('<body>')[1].split('</body>')[0].trim();
  const project = {
    title: 'MetaRPC · API header lab',
    markup: { language: 'html', content: markup.replace('<main>', '<main data-livecodes-lab>') },
    style: { language: 'css', content: read('style.css') },
    script: { language: 'javascript', content: [read('translations.js'), examples, read('lab.js')].join('\n') }
  };
  return { 'examples.js': examples, 'livecodes.json': JSON.stringify(project, null, 2) + '\n' };
}
if (require.main === module) {
  for (const [name, content] of Object.entries(build())) fs.writeFileSync(path.join(__dirname, name), content);
}
module.exports = build;
