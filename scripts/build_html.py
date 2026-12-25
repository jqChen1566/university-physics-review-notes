# -*- coding: utf-8 -*-
"""生成《大学物理（全一册）》期末复习资料的交互式 HTML 版本。
用法: python -I scripts/build_html.py <project_root> [--partial]
依赖: pandoc（--mathml）、KaTeX（tools/）；图片来自 html_build/figs/fig-NNN.png（先运行 scripts/extract_tikz.py）。
"""
import re, os, sys, json, base64, subprocess, html as htmlmod
from html.parser import HTMLParser

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith('--') \
       else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PARTIAL = '--partial' in sys.argv
LATEX = os.path.join(ROOT, 'latex')
WORK = os.path.join(ROOT, 'work')
BUILD = os.path.join(ROOT, 'html_build')
DOCX_FIGS = os.path.join(ROOT, 'html_build', 'figs')
OUT = os.path.join(ROOT, '大学物理（全一册）期末复习资料', '大学物理（全一册）期末复习资料.html')
CHAPTERS = [(1, '质点运动学'), (2, '牛顿定律'), (3, '动量守恒定律和能量守恒定律'), (4, '刚体转动'), (5, '静电场'), (6, '静电场中的导体和电介质'), (7, '恒定磁场'), (8, '电磁感应　电磁场'), (9, '振动'), (10, '波动'), (11, '光学')]
os.makedirs(BUILD, exist_ok=True)

# ============================ 轻量 DOM ============================
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class El:
    __slots__ = ('tag', 'attrs', 'children')
    def __init__(self, tag, attrs=None):
        self.tag = tag
        self.attrs = dict(attrs or {})
        self.children = []
    def text(self):
        return ''.join(ch if isinstance(ch, str) else ch.text() for ch in self.children)

class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = El('root')
        self.stack = [self.root]
    def handle_starttag(self, tag, attrs):
        el = El(tag, attrs)
        self.stack[-1].children.append(el)
        if tag not in VOID:
            self.stack.append(el)
    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(El(tag, attrs))
    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return
    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)

def parse_fragment(html):
    tb = TreeBuilder(); tb.feed(html); tb.close()
    return tb.root

def esc_text(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')

def ser(n):
    if isinstance(n, str):
        return esc_text(n)
    if n.tag == 'root':
        return ''.join(ser(c) for c in n.children)
    attrs = ''.join(' %s="%s"' % (k, esc_attr(v)) for k, v in n.attrs.items() if v is not None)
    if n.tag in VOID:
        return '<%s%s>' % (n.tag, attrs)
    return '<%s%s>%s</%s>' % (n.tag, attrs, ''.join(ser(c) for c in n.children), n.tag)

def els(node):
    return [c for c in node.children if isinstance(c, El)]

def clean_ws(s):
    return re.sub(r'\s+', ' ', s.replace('\u3000', ' ')).strip()

def text_no_annot(nd):
    if isinstance(nd, str):
        return nd
    if nd.tag == 'annotation':
        return ''
    return ''.join(text_no_annot(ch) for ch in nd.children)

# ============================ LaTeX 预处理 ============================
def fix_text_quad(s):
    r"""Replace \quad/\qquad in text mode with ideographic space; leave math untouched."""
    out = []; i = 0; n = len(s); mode = 'text'
    while i < n:
        c = s[i]
        if c == '\\' and i + 1 < n:
            nxt = s[i+1]
            if nxt == '\\':
                out.append(s[i:i+2]); i += 2; continue
            if mode == 'text' and nxt in '$(':
                out.append(s[i:i+2]); i += 2
                mode = 'math_inline' if nxt == '$' else 'math_paren'; continue
            if mode == 'text' and nxt == '[':
                out.append(s[i:i+2]); i += 2; mode = 'math_brack'; continue
            if mode == 'text' and nxt == '$':
                out.append(s[i:i+2]); i += 2; continue
            if mode.startswith('math') and (nxt in ')]' or (nxt == '$' and mode == 'math_inline')):
                out.append(s[i:i+2]); i += 2; mode = 'text'; continue
            if mode == 'text' and s.startswith('\\quad', i):
                out.append('\u3000'); i += 5
                if i < n and s[i] == ' ': i += 1
                continue
            if mode == 'text' and s.startswith('\\qquad', i):
                out.append('\u3000\u3000'); i += 6
                if i < n and s[i] == ' ': i += 1
                continue
            out.append(s[i:i+2]); i += 2; continue
        if c == '$':
            if i + 1 < n and s[i+1] == '$':
                out.append('$$'); i += 2
                mode = 'text' if mode == 'math_display' else 'math_display'; continue
            if mode == 'text':
                out.append('$'); i += 1; mode = 'math_inline'; continue
            if mode == 'math_inline':
                out.append('$'); i += 1; mode = 'text'; continue
            out.append('$'); i += 1; continue
        out.append(c); i += 1
    return ''.join(out)

def expand_arg(s, name, fmt):
    key = '\\' + name
    out = []; i = 0; n = len(s)
    while True:
        j = s.find(key, i)
        if j < 0:
            out.append(s[i:]); break
        k = j + len(key)
        if k >= n or s[k] != '{':
            out.append(s[i:k]); i = k; continue
        depth = 0; p = k
        while p < n:
            if s[p] == '{': depth += 1
            elif s[p] == '}':
                depth -= 1
                if depth == 0: break
            p += 1
        arg = s[k+1:p]
        out.append(s[i:j]); out.append(fmt(arg)); i = p + 1
    return ''.join(out)

def transform_tex(c, fig_state):
    path = os.path.join(LATEX, 'chapters', f'ch{c:02d}.tex')
    s = open(path, encoding='utf-8').read()
    # 1) TikZ -> includegraphics（按 9,10,11 章顺序全局编号，与 extract_tikz.py 一致）
    out = []; pos = 0
    while True:
        i = s.find('\\begin{tikzpicture}', pos)
        if i < 0:
            out.append(s[pos:]); break
        j = s.find('\\end{tikzpicture}', i)
        assert j > 0, ('unclosed tikz', c, i)
        j += len('\\end{tikzpicture}')
        fig_state[0] += 1
        idx = fig_state[0]
        img = os.path.join(DOCX_FIGS, 'fig-%03d.png' % idx).replace('\\', '/')
        if not os.path.exists(img) and not PARTIAL:
            raise FileNotFoundError(img)
        out.append(s[pos:i])
        out.append('\\includegraphics{%s}' % img)
        pos = j
    s = ''.join(out)
    # 2) equation* with \tag -> \[ ... \qquad (n) \]
    def eq_repl(m):
        body = m.group(1)
        body = re.sub(r'\\tag\{([^{}]*)\}', r'\\qquad (\1)', body)
        return '\\[' + body + '\\]'
    s = re.sub(r'\\begin\{equation\*\}(.*?)\\end\{equation\*\}', eq_repl, s, flags=re.S)
    # 3) custom environments / macros
    s = s.replace('\\begin{center}', '').replace('\\end{center}', '')
    s = s.replace('\\begin{keypoints}', '\\textbf{【核心要点】}\n').replace('\\end{keypoints}', '')
    s = re.sub(r'\\begin\{itemize\}\[[^\]]*\]', lambda m: '\\begin{itemize}', s)
    s = re.sub(r'\\begin\{enumerate\}\[[^\]]*\]', lambda m: '\\begin{enumerate}', s)
    s = s.replace('\\mbox{', '\\text{')
    s = expand_arg(s, 'exa', lambda a: '\\textbf{例 ' + a.strip() + '}\\ ')
    s = expand_arg(s, 'exac', lambda a: '\\textbf{课件例 ' + a.strip() + '}\\ ')
    s = expand_arg(s, 'xiti', lambda a: '\\textbf{习题 ' + a.strip() + '}\\ ')
    s = expand_arg(s, 'xitic', lambda a: '\\textbf{课件题 ' + a.strip() + '}\\ ')
    s = expand_arg(s, 'figcaption', lambda a: '\\textbf{【图注】} ' + a.strip())
    s = expand_arg(s, 'figlabel', lambda a: a)
    s = s.replace('\\hwtag', '\\textbf{（作业题）}\\ ')
    s = s.replace('\\analysis', '\\textbf{【分析】}\\ ')
    s = s.replace('\\sol', '\\textbf{【解】}\\ ')
    s = fix_text_quad(s)
    return s

def pandoc_convert(tex, fmt_from='latex'):
    in_p = os.path.join(BUILD, '_tmp_pandoc.tex')
    open(in_p, 'w', encoding='utf-8').write(tex)
    r = subprocess.run(['pandoc', in_p, '-f', fmt_from, '-t', 'html', '--mathml', '--wrap=none'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        raise RuntimeError('pandoc failed: ' + r.stderr[:800])
    if r.stderr.strip():
        sys.stderr.write(r.stderr[:500] + '\n')
    return r.stdout

# ============================ 章节结构解析 ============================
def first_strong(p):
    for i, ch in enumerate(p.children):
        if isinstance(ch, str):
            if ch.strip() == '': continue
            return None
        if ch.tag == 'strong':
            return i, ch
        return None
    return None

def convert_hw(nd):
    """把 <strong>（作业题）</strong> 改为 <span class="hwtag">，返回是否命中。"""
    hit = False
    if isinstance(nd, El):
        if nd.tag == 'strong' and nd.text().strip() == '（作业题）':
            nd.tag = 'span'; nd.attrs = {'class': 'hwtag'}; return True
        for ch in nd.children:
            if isinstance(ch, El) and convert_hw(ch): hit = True
    return hit

def normalize_sol_markers(nd):
    if isinstance(nd, El):
        if nd.tag == 'strong':
            tt = nd.text().strip()
            if tt in ('【解】', '【分析】'):
                nd.attrs['class'] = 'sol-label'
                nd.children = [tt[1:-1]]
                return
        for ch in nd.children:
            normalize_sol_markers(ch)

def parse_chapter(c, name, frag):
    root = parse_fragment(frag)
    nodes = [nd for nd in root.children if not (isinstance(nd, str) and nd.strip() == '')]
    kps = []
    state = {'kp': None, 'mode': None, 'group': None, 'prob': None, 'in_sol': False, 'in_kp_block': False, 'group_label': ''}

    def ensure_group(kind, label=None):
        kp = state['kp']
        label = label or state.get('group_label') or ('教材例题' if kind == 'example' else '课件习题')
        for g in kp['groups']:
            if g['kind'] == kind and g['label'] == label:
                state['group'] = g; return g
        g = {'kind': kind, 'label': label, 'problems': []}
        kp['groups'].append(g); state['group'] = g; return g

    def finalize_prob():
        state['prob'] = None; state['in_sol'] = False

    def add_generic(nd):
        if state['in_kp_block'] and isinstance(nd, El) and nd.tag in ('ul', 'ol'):
            state['kp']['keypoints'].append(nd); return
        state['in_kp_block'] = False
        convert_hw(nd)
        prob = state['prob']
        if prob is not None:
            if state['in_sol']:
                normalize_sol_markers(nd); prob['sol'].append(nd)
            else: prob['body'].append(nd)
        elif state['kp'] is not None:
            state['kp']['others'].append(nd)

    def start_problem(p, kind, num, sidx, strong, prefix=None):
        finalize_prob()
        strong.tag = 'span'; strong.attrs = {'class': 'ptag'}
        p.attrs['class'] = 'prob-head'
        hw = convert_hw(p)
        g = ensure_group(kind)
        if prefix is None:
            prefix = 'ex-' if kind == 'example' else 'xiti-'
        ident = prefix + num
        prob = {'kind': kind, 'num': num, 'id': ident, 'hw': hw, 'body': [p], 'sol': [], 'pref': prefix}
        g['problems'].append(prob)
        state['prob'] = prob; state['in_sol'] = False
        # 若同一段落后半部分出现 【解】/【分析】（\sol 未另起段），拆出解答
        for i, ch in enumerate(p.children):
            if isinstance(ch, El) and ch.tag == 'strong':
                tt = ch.text().strip()
                if tt in ('【解】', '【分析】'):
                    before_children = p.children[:i]; after_children = p.children[i+1:]
                    ch.attrs = {'class': 'sol-label'}; ch.children = [tt[1:-1]]
                    p.children = before_children
                    afterp = El('p', {}); afterp.children = [ch] + after_children
                    normalize_sol_markers(afterp)
                    prob['sol'].append(afterp); state['in_sol'] = True
                    break

    for nd in nodes:
        if isinstance(nd, El) and nd.tag == 'h1':
            finalize_prob(); continue
        if isinstance(nd, El) and nd.tag == 'h2':
            finalize_prob()
            title = clean_ws(text_no_annot(nd))
            title_html = ''.join(ser(ch) for ch in nd.children).strip()
            kp = {'title': title, 'title_html': title_html, 'id': 'kp-%d-%d' % (c, len(kps) + 1), 'keypoints': [], 'groups': [], 'others': []}
            kps.append(kp); state['kp'] = kp; state['mode'] = None; state['group'] = None; state['in_kp_block'] = False
            continue
        if state['kp'] is None:
            continue
        if isinstance(nd, El) and nd.tag == 'h3':
            finalize_prob(); state['in_kp_block'] = False
            t = nd.text().strip()
            if any(k in t for k in ('教材例题', '课件例题', '课件习题', '作业题', '课后习题')):
                state['group_label'] = t
                if '例题' in t:
                    state['mode'] = 'example'; ensure_group('example', t)
                else:
                    state['mode'] = 'exercise'; ensure_group('exercise', t)
            else: state['kp']['others'].append(nd)
            continue
        if isinstance(nd, El) and nd.tag == 'p':
            fs = first_strong(nd)
            ftext = fs[1].text().strip() if fs else ''
            marker_any = None
            for _i, _ch in enumerate(nd.children):
                if isinstance(_ch, El) and _ch.tag == 'strong':
                    _t = _ch.text().strip()
                    if _t in ('【图注】', '【核心要点】'):
                        marker_any = (_i, _ch, _t); break
            if marker_any is not None:
                _i, _ch, _t = marker_any
                nd.children = nd.children[:_i] + nd.children[_i+1:]
                if _t == '【核心要点】':
                    finalize_prob(); state['in_kp_block'] = True; continue
                nd.attrs['class'] = (nd.attrs.get('class', '') + ' figcaption').strip()
                add_generic(nd); continue
            if ftext and re.match(r'^课件例\s*\d', ftext):
                num = ftext[3:].strip()
                start_problem(nd, 'example', num, fs[0], fs[1], prefix='kex-'); continue
            if ftext and re.match(r'^例\s*\d', ftext):
                num = ftext[1:].strip()
                start_problem(nd, 'example', num, fs[0], fs[1], prefix='ex-'); continue
            if ftext and re.match(r'^课件题\s*', ftext):
                num = ftext[3:].strip()
                start_problem(nd, 'exercise', num, fs[0], fs[1], prefix='kxiti-'); continue
            if ftext and re.match(r'^习题\s*\d', ftext):
                num = ftext[2:].strip()
                start_problem(nd, 'exercise', num, fs[0], fs[1], prefix='xiti-'); continue
            # 检查段落内部是否含 【解】/【分析】 标记（可能出现在段中）
            midx = None; mlabel = None
            for i, ch in enumerate(nd.children):
                if isinstance(ch, El) and ch.tag == 'strong':
                    tt = ch.text().strip()
                    if tt in ('【解】', '【分析】'):
                        midx = i; mlabel = tt[1:-1]; mnode = ch; break
            if midx is not None:
                before_children = nd.children[:midx]
                after_children = nd.children[midx+1:]
                mnode.attrs = {'class': 'sol-label'}; mnode.children = [mlabel]
                if any((not isinstance(x, str)) or x.strip() for x in before_children):
                    before = El('p', dict(nd.attrs)); before.children = before_children
                    if state['prob'] is not None and not state['in_sol']:
                        state['prob']['body'].append(before)
                    else:
                        add_generic(before)
                after = El('p', {}); after.children = [mnode] + after_children
                normalize_sol_markers(after)
                if state['prob'] is not None:
                    state['prob']['sol'].append(after); state['in_sol'] = True
                    state['in_kp_block'] = False
                else:
                    add_generic(after)
                continue
        add_generic(nd)
    return kps

# ============================ 讲解 markdown 解析 ============================
def parse_explain(c):
    path = os.path.join(WORK, 'explain_ch%02d.md' % c)
    if not os.path.exists(path):
        return []
    md = open(path, encoding='utf-8').read()
    html = pandoc_convert(md, 'markdown')
    root = parse_fragment(html)
    out = []  # list of dict {'plain':[nodes], 'detail':[nodes]}
    cur = None; mode = None
    for nd in root.children:
        if isinstance(nd, str):
            if nd.strip() == '': continue
            if cur is not None and mode: cur[mode].append(nd)
            continue
        if nd.tag in ('h1', 'h2'):
            t = clean_ws(nd.text())
            m = re.search(r'知识点\s*(\d+)', t)
            if m or nd.tag == 'h2':
                cur = {'plain': [], 'detail': [], 'title': t}
                out.append(cur); mode = None
            continue
        if nd.tag == 'h3':
            t = clean_ws(nd.text())
            if '通俗' in t: mode = 'plain'
            elif '详细' in t: mode = 'detail'
            else: mode = None
            continue
        if cur is not None and mode:
            cur[mode].append(nd)
    return out

# ============================ HTML 组装 ============================
def p_snippet(prob, limit=72):
    if not prob['body']:
        return ''
    def _pt(n):
        if isinstance(n, str): return n
        if 'figcaption' in (n.attrs.get('class', '') or ''): return ''
        return text_no_annot(n)
    txt = clean_ws(''.join(_pt(n) for n in prob['body']))
    txt = re.sub(r'^(例\s*[\d.]+|习题\s*[\d\-]+)', '', txt).strip()
    txt = txt.replace('【图注】', '').strip()
    txt = re.sub(r'^（教材[^）]*）\s*', '', txt)
    txt = re.sub(r'^（作业题）\s*', '', txt)
    return txt[:limit]

def build_chapter(ch):
    c = ch['c']; name = ch['name']; kps = ch['kps']
    n_ex = sum(len(g['problems']) for kp in kps for g in kp['groups'] if g['kind'] == 'example')
    n_xt = sum(len(g['problems']) for kp in kps for g in kp['groups'] if g['kind'] == 'exercise')
    n_hw = sum(1 for kp in kps for g in kp['groups'] for p in g['problems'] if p['hw'])
    parts = []
    parts.append('<section class="chapter" id="ch%d" data-chapter="%d">' % (c, c))
    parts.append('<div class="chapter-head">')
    parts.append('<div class="ch-eyebrow">CHAPTER %d</div>' % c)
    parts.append('<h1 id="ch-%d">第 %d 章　%s</h1>' % (c, c, name))
    parts.append('<p class="ch-meta">%d 个知识点 · %d 道例题 · %d 道习题 · %d 道作业题</p>' % (len(kps), n_ex, n_xt, n_hw))
    parts.append('<div class="kp-chips">' + ''.join(
        '<a href="#%s">%s</a>' % (kp['id'], clean_ws(kp['title']).split('：', 1)[-1]) for kp in kps) + '</div>')
    parts.append('</div>')
    for ki, kp in enumerate(kps):
        parts.append('<section class="kp" id="%s">' % kp['id'])
        # h2
        title = kp['title']
        m = re.match(r'^知识点\s*(\d+)\s*[：:]\s*(.*)$', title)
        th = kp.get('title_html') or htmlmod.escape(title)
        if m:
            th2 = re.sub(r'^知识点\s*\d+\s*[：:]\s*', '', th)
            if not th2: th2 = htmlmod.escape(m.group(2))
            h2 = '<h2 id="%s-h"><span class="kpnum">知识点 %s</span><span class="kptitle">%s</span></h2>' % (kp['id'], m.group(1), th2)
        else:
            h2 = '<h2 id="%s-h">%s</h2>' % (kp['id'], th)
        parts.append(h2)
        # keypoints
        if kp['keypoints']:
            parts.append('<div class="keypoints"><div class="box-head">核心要点</div>')
            for nd in kp['keypoints']:
                parts.append(ser(nd))
            parts.append('</div>')
        # others (rare)
        for nd in kp['others']:
            parts.append(ser(nd))
        # explanations
        ex = ch['explain'][ki] if ki < len(ch['explain']) else None
        if ex and (ex['plain'] or ex['detail']):
            parts.append('<div class="explain">')
            if ex['plain']:
                parts.append('<div class="exp-card exp-plain"><div class="exp-head">通俗讲解</div><div class="exp-body">')
                parts.extend(ser(n) for n in ex['plain']); parts.append('</div></div>')
            if ex['detail']:
                parts.append('<div class="exp-card exp-detail"><div class="exp-head">详细讲解</div><div class="exp-body">')
                parts.extend(ser(n) for n in ex['detail']); parts.append('</div></div>')
            parts.append('</div>')
        # groups
        for g in kp['groups']:
            if not g['problems']: continue
            parts.append('<h3 class="group-title">%s</h3>' % g['label'])
            for prob in g['problems']:
                cls = 'problem ' + prob['kind'] + (' hw' if prob['hw'] else '')
                parts.append('<article class="%s" id="%s">' % (cls, prob['id']))
                for n in prob['body']:
                    parts.append(ser(n))
                if prob['sol']:
                    parts.append('<details class="solution"><summary><span class="chev"></span>'
                                 '<span class="sc-close">显示解答</span><span class="sc-open">收起解答</span></summary>'
                                 '<div class="sol-body">')
                    for n in prob['sol']:
                        parts.append(ser(n))
                    parts.append('</div></details>')
                parts.append('</article>')
        parts.append('</section>')
    parts.append('</section>')
    return ''.join(parts)

def img_to_data_uri(src):
    if src.startswith('data:'):
        return src
    base = os.path.basename(src)
    p = os.path.join(DOCX_FIGS, base)
    if not os.path.exists(p):
        mm = re.search(r'(\d+)', base)
        if mm and os.path.isdir(DOCX_FIGS):
            n = int(mm.group(1))
            for cand in ('fig-%03d.png' % n, 'fig-%02d.png' % n, 'fig-%d.png' % n):
                pp = os.path.join(DOCX_FIGS, cand)
                if os.path.exists(pp):
                    p = pp; break
        if not os.path.exists(p):
            if os.path.exists(src):
                p = src
            elif os.path.exists(os.path.join(ROOT, 'latex', src)):
                p = os.path.join(ROOT, 'latex', src)
            else:
                return src
    data = base64.b64encode(open(p, 'rb').read()).decode('ascii')
    return 'data:image/png;base64,' + data

def embed_images_in_html(html):
    # replace <img ... src="..."> attributes
    def repl_img(m):
        tag = m.group(0)
        tag = re.sub(r'src="([^"]+)"', lambda mm: 'src="%s"' % img_to_data_uri(mm.group(1)), tag, count=1)
        return tag
    return re.sub(r'<img\b[^>]*>', repl_img, html)

def embed_images_in_el(nd):
    if isinstance(nd, El):
        if nd.tag == 'img' and 'src' in nd.attrs:
            nd.attrs['src'] = img_to_data_uri(nd.attrs['src'])
            nd.attrs['class'] = (nd.attrs.get('class', '') + ' fig-img').strip()
        for ch in nd.children:
            embed_images_in_el(ch)


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html_assets import CSS, JS, HERO, PAGE
# ============================ KaTeX 静态预渲染（替代 MathML） ============================
def katex_css_with_fonts(root):
    kdir = os.path.join(root, 'tools', 'node_modules', 'katex', 'dist')
    css = open(os.path.join(kdir, 'katex.min.css'), encoding='utf-8').read()
    def repl(m):
        fn = m.group(1)
        p = os.path.join(kdir, fn)
        data = base64.b64encode(open(p, 'rb').read()).decode('ascii')
        return 'url(data:font/woff2;base64,%s) format("woff2")' % data
    css = re.sub(r'url\((fonts/[^)]+\.woff2)\) format\("woff2"\)(?:,url\(fonts/[^)]+\.woff\) format\("woff"\),url\(fonts/[^)]+\.ttf\) format\("truetype"\))?', repl, css, flags=re.S)
    return css

def apply_katex(html, root):
    kdir = os.path.join(root, 'tools', 'node_modules', 'katex', 'dist')
    js = os.path.join(root, 'tools', 'katex_render.js')
    css = katex_css_with_fonts(root)
    pat = re.compile(r'<math\b[^>]*>.*?</math>', re.S)
    matches = list(pat.finditer(html))
    def info(m):
        tag = m.group(0); head = tag.split('>', 1)[0]
        disp = ('display="block"' in head) or ("display='block'" in head)
        am = re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>', tag, re.S)
        tex = htmlmod.unescape(am.group(1)) if am else ''
        return disp, tex
    if not matches:
        return html.replace('<style>', '<style>\n' + css + '\n', 1)
    keys = {}; items = []
    for m in matches:
        disp, tex = info(m); key = (tex, disp)
        if key not in keys:
            keys[key] = len(items); items.append({'tex': tex, 'd': disp})
    os.makedirs(BUILD, exist_ok=True)
    in_p = os.path.join(BUILD, 'katex_in.json'); out_p = os.path.join(BUILD, 'katex_out.json')
    json.dump(items, open(in_p, 'w', encoding='utf-8'), ensure_ascii=False)
    r = subprocess.run(['node', js, in_p, out_p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    sys.stderr.write(r.stdout.strip() + '\n')
    if r.returncode != 0:
        sys.stderr.write(r.stderr[:600] + '\n')
        return html.replace('<style>', '<style>\n' + css + '\n', 1)
    outs = json.load(open(out_p, encoding='utf-8'))
    bad = []
    def repl(m):
        disp, tex = info(m); res = outs[keys[(tex, disp)]]
        if res.get('ok'):
            return res['html']
        bad.append((tex, res.get('err', '')))
        return m.group(0)
    html2 = pat.sub(repl, html)
    if bad:
        seen = set(); shown = 0
        sys.stderr.write('KaTeX failures: %d\n' % len(bad))
        for t, e in bad:
            k = (t, e[:100])
            if k in seen: continue
            seen.add(k); shown += 1
            if shown <= 12: sys.stderr.write('  FAIL: %s || %s\n' % (t[:100], e[:120]))
    html2 = html2.replace('<style>', '<style>\n' + css + '\n', 1)
    return html2

def main():
    ch_data = []
    fig_state = [0]
    for c, name in CHAPTERS:
        path = os.path.join(LATEX, 'chapters', 'ch%02d.tex' % c)
        tex = open(path, encoding='utf-8').read()
        if len(tex.splitlines()) <= 2:
            if PARTIAL:
                print('[partial] skip empty chapter', c); continue
            raise RuntimeError('chapter %d is placeholder' % c)
        lt = transform_tex(c, fig_state)
        frag = pandoc_convert(lt, 'latex')
        kps = parse_chapter(c, name, frag)
        for kp in kps:
            for ul in kp['keypoints']:
                embed_images_in_el(ul)
            for nd in kp['others']:
                embed_images_in_el(nd)
            for g in kp['groups']:
                for pr in g['problems']:
                    for nd in pr['body']:
                        embed_images_in_el(nd)
                    for nd in pr['sol']:
                        embed_images_in_el(nd)
        explain = parse_explain(c)
        for ex in explain:
            for nd in ex['plain']:
                embed_images_in_el(nd)
            for nd in ex['detail']:
                embed_images_in_el(nd)
        if explain and len(explain) != len(kps):
            sys.stderr.write('WARN explain_ch%02d count %d != kp count %d\n' % (c, len(explain), len(kps)))
        ch_data.append({'c': c, 'name': name, 'kps': kps, 'explain': explain})
        print('chapter %d: %d kps, %d figs total, explain=%d' % (c, len(kps), fig_state[0], len(explain)))

    tot_kp = sum(len(ch['kps']) for ch in ch_data)
    tot_ex = sum(1 for ch in ch_data for kp in ch['kps'] for g in kp['groups'] if g['kind'] == 'example' for _ in g['problems'])
    tot_xt = sum(1 for ch in ch_data for kp in ch['kps'] for g in kp['groups'] if g['kind'] == 'exercise' for _ in g['problems'])
    tot_hw = sum(1 for ch in ch_data for kp in ch['kps'] for g in kp['groups'] for p in g['problems'] if p['hw'])

    sidebar = []; cards = []
    idx_kp = []; idx_ex = []; idx_xt = []; idx_hw = []
    search_data = []; chapter_html = []
    for ch in ch_data:
        c = ch['c']; name = ch['name']; kps = ch['kps']
        nex = sum(1 for kp in kps for g in kp['groups'] if g['kind'] == 'example' for _ in g['problems'])
        nxt = sum(1 for kp in kps for g in kp['groups'] if g['kind'] == 'exercise' for _ in g['problems'])
        nhw = sum(1 for kp in kps for g in kp['groups'] for p in g['problems'] if p['hw'])
        sidebar.append('<div class="side-group"><a class="side-ch" href="#ch%d">第 %d 章　%s</a><ul>' % (c, c, name))
        for kp in kps:
            t = kp['title']
            sidebar.append('<li><a class="side-kp" href="#%s">%s</a></li>' % (kp['id'], htmlmod.escape(t)))
            search_data.append({'k': '知识点', 'l': t, 'd': '第 %d 章 %s' % (c, name), 'h': '#' + kp['id']})
        sidebar.append('</ul></div>')
        cards.append('<a class="hcard" href="#ch%d"><span class="hc-num">第 %d 章</span><span class="hc-name">%s</span><span class="hc-meta">%d 个知识点 · %d 例题 · %d 习题</span></a>' % (c, c, name, len(kps), nex, nxt))
        idx_kp.append('<div class="idx-block"><h3><a href="#ch%d">第 %d 章　%s</a></h3><ol class="idx-kp-list">' % (c, c, name))
        for kp in kps:
            idx_kp.append('<li><a href="#%s">%s</a></li>' % (kp['id'], htmlmod.escape(kp['title'])))
        idx_kp.append('</ol></div>')
        idx_ex.append('<div class="idx-block"><h3>第 %d 章　%s</h3><div class="idx-grid">' % (c, name))
        idx_xt.append('<div class="idx-block"><h3>第 %d 章　%s</h3><div class="idx-grid">' % (c, name))
        idx_hw.append('<div class="idx-block"><h3>第 %d 章　%s</h3><div class="idx-grid">' % (c, name))
        for kp in kps:
            for g in kp['groups']:
                for pr in g['problems']:
                    snip = p_snippet(pr); es = htmlmod.escape(snip)
                    if pr['kind'] == 'example':
                        lab = ('课件例 ' if pr.get('pref') == 'kex-' else '例 ') + pr['num']
                        idx_ex.append('<a class="idx-item" href="#%s" title="%s"><b>%s</b><span class="idx-snip">%s</span></a>' % (pr['id'], htmlmod.escape(snip, quote=True), lab, es))
                        search_data.append({'k': '例题', 'l': pr['num'], 'd': snip, 'h': '#' + pr['id']})
                    else:
                        hwcl = ' hw' if pr['hw'] else ''
                        badge = '<span class="mini-hw">作业题</span>' if pr['hw'] else ''
                        lab = ('课件题 ' if pr.get('pref') == 'kxiti-' else '习题 ') + pr['num']
                        idx_xt.append('<a class="idx-item%s" href="#%s" title="%s"><b>%s%s</b><span class="idx-snip">%s</span></a>' % (hwcl, pr['id'], htmlmod.escape(snip, quote=True), lab, badge, es))
                        if pr['hw']:
                            idx_hw.append('<a class="idx-item hw" href="#%s" title="%s"><b>习题 %s</b><span class="idx-snip">%s</span></a>' % (pr['id'], htmlmod.escape(snip, quote=True), pr['num'], es))
                        search_data.append({'k': '习题', 'l': pr['num'] + ('（作业题）' if pr['hw'] else ''), 'd': snip, 'h': '#' + pr['id']})
        idx_ex.append('</div></div>'); idx_xt.append('</div></div>'); idx_hw.append('</div></div>')
        chapter_html.append(build_chapter(ch))

    stats = ('<div class="stat"><b>%d</b><span>章（第 1–11 章）</span></div>'
             '<div class="stat"><b>%d</b><span>个知识点</span></div>'
             '<div class="stat"><b>%d</b><span>道例题</span></div>'
             '<div class="stat"><b>%d</b><span>道习题</span></div>'
             '<div class="stat"><b>%d</b><span>道作业题</span></div>') % (len(ch_data), tot_kp, tot_ex, tot_xt, tot_hw)
    hero = HERO.replace('__STATS__', stats).replace('__CARDS__', ''.join(cards))
    sidebar.append('<div class="side-quick"><a href="#index">总索引（知识点 / 例题 / 习题 / 作业题）</a>'
                   '<a href="#idx-hw">作业题速查（%d 道）</a></div>' % tot_hw)
    sb = ''.join(sidebar)

    note_style = 'font-family:var(--font-ui);font-size:.86rem;color:var(--muted)'
    index_html = (
        '<section class="index-section" id="index">\n'
        '<h2 id="index-h">总索引</h2>\n'
        '<div class="idx-tabs" role="tablist">\n'
        '<button class="idx-tab active" data-tab="kp">知识点（%d）</button>\n'
        '<button class="idx-tab" data-tab="ex">全部例题（%d）</button>\n'
        '<button class="idx-tab" data-tab="xt">全部习题（%d）</button>\n'
        '<button class="idx-tab" data-tab="hw">作业题（%d）</button>\n'
        '</div>\n'
        '<div class="idx-panel active" id="idx-kp">%s</div>\n'
        '<div class="idx-panel" id="idx-ex">%s</div>\n'
        '<div class="idx-panel" id="idx-xt">%s</div>\n'
        '<div class="idx-panel" id="idx-hw"><p style="%s">以下为任课教师布置过的平时作业，共 %d 道，是期末复习重点（正文中题号后以红色「（作业题）」标注）。</p>%s</div>\n'
        '</section>'
    ) % (tot_kp, tot_ex, tot_xt, tot_hw, ''.join(idx_kp), ''.join(idx_ex), ''.join(idx_xt), note_style, tot_hw, ''.join(idx_hw))

    ch_html = '\n'.join(chapter_html)
    ch_html = re.sub(r'<p>(\s*<img[^>]*>)\s*<strong>【图注】</strong>', r'<p class="figcaption">\1', ch_html)
    ch_html = ch_html.replace('<strong>【图注】</strong>', '')
    html = PAGE.replace('__CSS__', CSS).replace('__SIDEBAR__', sb).replace('__HERO__', hero) \
               .replace('__INDEX__', index_html).replace('__CHAPTERS__', ch_html) \
               .replace('__SEARCH_JSON__', json.dumps(search_data, ensure_ascii=False)) \
               .replace('__JS__', JS)
    html = apply_katex(html, ROOT)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(html)
    print('written', OUT, len(html), 'bytes | kps', tot_kp, 'examples', tot_ex, 'exercises', tot_xt, 'hw', tot_hw)

if __name__ == '__main__':
    main()
