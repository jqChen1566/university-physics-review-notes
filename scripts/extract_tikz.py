import re, json, os, sys, shutil, subprocess

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
B = os.path.join(ROOT, 'html_build')
FIGDIR = os.path.join(B, 'figs')
os.makedirs(FIGDIR, exist_ok=True)
for f in os.listdir(FIGDIR):
    os.remove(os.path.join(FIGDIR, f))

figs = []
macros = []
for c in range(1, 12):
    p = os.path.join(ROOT, 'latex', 'chapters', f'ch{c:02d}.tex')
    s = open(p, encoding='utf-8').read()
    for line in s.splitlines():
        if re.match(r'^\s*\\(newcommand|renewcommand|def|DeclareMathOperator)\b', line):
            if line not in macros:
                macros.append(line)
    out = []; pos = 0
    while True:
        i = s.find('\\begin{tikzpicture}', pos)
        if i < 0:
            out.append(s[pos:]); break
        j = s.find('\\end{tikzpicture}', i)
        assert j > 0, (c, i)
        j += len('\\end{tikzpicture}')
        block = s[i:j]
        figs.append({'ch': c, 'block': block})
        out.append(s[pos:i])
        out.append(f'<<<TIKZ:{len(figs)-1}>>>')
        pos = j
    t = ''.join(out)
    open(os.path.join(B, f'ch{c:02d}_marked.tex'), 'w', encoding='utf-8').write(t)
    print(f'ch{c:02d}: figures so far {len(figs)}')
json.dump(figs, open(os.path.join(B, 'tikz_blocks.json'), 'w', encoding='utf-8'), ensure_ascii=False)
# compile all tikz figs with preview
for name in ['scipub.cls', 'slashbox.sty', 'style.sty']:
    shutil.copyfile(os.path.join(ROOT, 'latex', name), os.path.join(B, name))
parts = [r'''\documentclass[ttf]{scipub}
\usepackage{style}
\usepackage[active,tightpage]{preview}
\setlength\PreviewBorder{3pt}
\pagestyle{empty}
''']
parts += macros
parts.append('\n\\begin{document}\n')
for f in figs:
    parts.append('\\begin{preview}\n' + f['block'] + '\n\\end{preview}\n')
parts.append('\\end{document}\n')
open(os.path.join(B, 'figs.tex'), 'w', encoding='utf-8').write(''.join(parts))
print('total figs', len(figs))

# compile (two passes not needed for tightpage, but do once) and render png
r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'figs.tex'], cwd=B,
                   capture_output=True, text=True, encoding='utf-8', errors='replace')
print('xelatex figs rc=', r.returncode)
if r.returncode != 0:
    print(r.stdout[-3000:])
    sys.exit(1)
import fitz
doc = fitz.open(os.path.join(B, 'figs.pdf'))
meta = {}
for i, page in enumerate(doc, 1):
    pix = page.get_pixmap(dpi=200)
    fn = f'fig-{i:03d}.png'
    pix.save(os.path.join(FIGDIR, fn))
    wcm = page.rect.width / 72 * 2.54
    hcm = page.rect.height / 72 * 2.54
    meta[str(i)] = {'file': f'figs/{fn}', 'wpx': pix.width, 'hpx': pix.height, 'wcm': round(wcm, 2), 'hcm': round(hcm, 2)}
json.dump(meta, open(os.path.join(B, 'fig_meta.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('rendered', len(meta), 'pngs')
