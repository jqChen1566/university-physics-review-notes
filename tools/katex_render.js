// 读取 {tex, d} JSON 数组，用 KaTeX 渲染为静态 HTML；输出 [{ok, html|err}]
const fs = require('fs');
const katex = require('katex');
const [,, inFile, outFile] = process.argv;
const items = JSON.parse(fs.readFileSync(inFile, 'utf8'));
const out = items.map(function (it) {
  try {
    const html = katex.renderToString(it.tex, {displayMode: !!it.d, throwOnError: true, strict: 'ignore', trust: false, output: 'html'});
    return {ok: true, html: html};
  } catch (e) {
    return {ok: false, err: String(e && e.message ? e.message : e)};
  }
});
fs.writeFileSync(outFile, JSON.stringify(out));
const bad = out.filter(function (x) { return !x.ok; });
console.log('katex rendered', items.length, 'errors', bad.length);
if (bad.length) { bad.slice(0, 5).forEach(function (b) { console.log('ERR:', b.err); }); }
