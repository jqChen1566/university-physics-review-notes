import re, os

ROOT = r"D:\project2"
NEW = {
    1: ["1-8", "1-15", "1-26", "1-29"],
    3: ["3-14", "3-21", "3-25"],
    4: ["4-10", "4-14", "4-24"],
    5: ["5-16", "5-17", "5-24", "5-31"],
    6: ["6-8", "6-16", "6-22", "6-25"],
    7: ["7-13", "7-15", "7-20", "7-29", "7-37"],
    8: ["8-6", "8-13", "8-21", "8-25"],
    9: ["9-13", "9-28", "9-35"],
    10: ["10-11", "10-13"],
    11: ["11-11", "11-17", "11-18", "11-29", "11-38"],
}
DUP = {"5-11", "7-17", "8-14", "8-28", "10-30"}

def src_path(i):
    if i <= 8:
        return os.path.join(ROOT, "physics_review", "latex", "chapters", f"ch{i:02d}.tex")
    return os.path.join(ROOT, "01-002_physics-review-vol2", "latex", "chapters", f"ch{i:02d}.tex")

out_dir = os.path.join(ROOT, "01-008_physics-review-full", "work", "homework_new_tex")
os.makedirs(out_dir, exist_ok=True)
total = 0
for ch, nums in NEW.items():
    src = open(src_path(ch), encoding="utf-8").read()
    blocks = []
    missing = []
    for num in nums:
        pat = re.compile(r"\\xiti\{" + re.escape(num) + r"\}")
        m = pat.search(src)
        if not m:
            missing.append(num)
            continue
        nxt = len(src)
        for mm in re.finditer(r"\\xiti\{[^}]+\}", src[m.end():]):
            nxt = min(nxt, m.end() + mm.start())
        for marker in [r"\section{", r"\subsection*{", r"\chapter{"]:
            idx = src.find(marker, m.end())
            if idx != -1:
                nxt = min(nxt, idx)
        block = src[m.start():nxt].strip()
        # strip existing hwtag if any to retag uniformly
        block = block.replace(r"\hwtag", "")
        if r"\hwtag" not in block:
            block = block.replace("\\xiti{" + num + "}", "\\xiti{" + num + "}\\hwtag", 1)
        blocks.append(block)
        total += 1
    out = os.path.join(out_dir, f"ch{ch:02d}_added_homework.tex")
    open(out, "w", encoding="utf-8").write("\n\n% ==============================\n\n".join(blocks) + "\n")
    print(f"ch{ch:02d}: extracted {len(blocks)}/{len(nums)} missing={missing}")
print("total extracted", total, "expected", sum(len(v) for v in NEW.values()))
