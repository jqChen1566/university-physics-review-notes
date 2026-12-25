import re, os

ROOT = r"D:\project2"
OUT = os.path.join(ROOT, "01-008_physics-review-full", "work", "tex_sources")
OUT_FINAL = os.path.join(ROOT, "01-008_physics-review-full", "latex", "chapters")
os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT_FINAL, exist_ok=True)

def src_path(i):
    if i <= 8:
        return os.path.join(ROOT, "physics_review", "latex", "chapters", f"ch{i:02d}.tex")
    return os.path.join(ROOT, "01-002_physics-review-vol2", "latex", "chapters", f"ch{i:02d}.tex")

xiti_re = re.compile(r"\\xiti\{[^}]+\}")

def strip_exercises_keep_hw(src):
    """Replace every 课后习题 region with a 作业题 region containing only hwtag blocks."""
    marker = r"\subsection*{课后习题}"
    pos = 0
    out = []
    while True:
        idx = src.find(marker, pos)
        if idx == -1:
            out.append(src[pos:])
            break
        out.append(src[pos:idx])
        # region ends at next \section{ or \chapter{ or EOF
        nxt_sec = src.find(r"\section{", idx + len(marker))
        nxt_chap = src.find(r"\chapter{", idx + len(marker))
        ends = [e for e in [nxt_sec, nxt_chap] if e != -1]
        end = min(ends) if ends else len(src)
        region = src[idx + len(marker):end]
        matches = list(xiti_re.finditer(region))
        kept = []
        for k, m in enumerate(matches):
            b_start = m.start()
            b_end = matches[k + 1].start() if k + 1 < len(matches) else len(region)
            block = region[b_start:b_end].strip()
            head = region[m.end():m.end() + 40]
            if head.lstrip().startswith(r"\hwtag"):
                kept.append(block)
        if kept:
            out.append("\\subsection*{作业题}\n\n" + "\n\n".join(kept) + "\n\n")
        pos = end
    return "".join(out)

for i in range(1, 12):
    src = open(src_path(i), encoding="utf-8").read()
    base = strip_exercises_keep_hw(src)
    with open(os.path.join(OUT, f"ch{i:02d}_base.tex"), "w", encoding="utf-8") as f:
        f.write(base)
    # final chapter starts as baseline; courseware items will be inserted by editors
    with open(os.path.join(OUT_FINAL, f"ch{i:02d}.tex"), "w", encoding="utf-8") as f:
        f.write(base)
    print(f"ch{i:02d}: {len(src)} -> {len(base)} chars; kept hw {base.count(r'\hwtag')}; exa {base.count(r'\exa{')}; leftovers xiti {base.count(r'\xiti{')}")
