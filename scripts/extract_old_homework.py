import re, os

ROOT = r"D:\project2"
CHAPTERS = []
for i in range(1, 9):
    CHAPTERS.append((f"ch{i:02d}", os.path.join(ROOT, "physics_review", "latex", "chapters", f"ch{i:02d}.tex")))
for i in range(9, 12):
    CHAPTERS.append((f"ch{i:02d}", os.path.join(ROOT, "01-002_physics-review-vol2", "latex", "chapters", f"ch{i:02d}.tex")))

out_dir = os.path.join(ROOT, "01-008_physics-review-full", "work", "homework_old")
os.makedirs(out_dir, exist_ok=True)

total = 0
all_lines = []
for name, path in CHAPTERS:
    src = open(path, encoding="utf-8").read()
    # split at \xiti{...} boundaries
    pat = re.compile(r"\\xiti\{([^}]+)\}(\\hwtag)?")
    matches = list(pat.finditer(src))
    blocks = []
    for k, m in enumerate(matches):
        if not m.group(2):
            continue
        start = m.start()
        # end at next \xiti, next \section, or next \subsection*
        nxt = len(src)
        for mm in pat.finditer(src, m.end()):
            nxt = min(nxt, mm.start())
        for marker in [r"\section{", r"\subsection*{", r"\chapter{"]:
            idx = src.find(marker, m.end())
            if idx != -1:
                nxt = min(nxt, idx)
        blocks.append(src[start:nxt].strip())
    total += len(blocks)
    with open(os.path.join(out_dir, f"{name}_homework.tex"), "w", encoding="utf-8") as f:
        f.write("\n\n% ==============================\n\n".join(blocks) + "\n")
    all_lines.append(f"## {name}：{len(blocks)} 道")
    all_lines.append("")
    for b in blocks:
        num = re.match(r"\\xiti\{([^}]+)\}", b).group(1)
        all_lines.append(f"- {num}")
    all_lines.append("")

with open(os.path.join(out_dir, "index.md"), "w", encoding="utf-8") as f:
    f.write("# 旧版作业题清单（第 1–11 章）\n\n")
    f.write("\n".join(all_lines))
print("total homework:", total)
