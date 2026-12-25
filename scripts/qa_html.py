import re, os, sys
p = r"D:\project2\01-008_physics-review-full\大学物理（全一册）期末复习资料\大学物理（全一册）期末复习资料.html"
h = open(p, encoding="utf-8").read()
print("size MB", round(len(h.encode("utf-8")) / 1e6, 2))
print("chapters", len(re.findall(r'<section class="chapter"', h)))
print("kps", len(re.findall(r'<section class="kp"', h)))
probs = re.findall(r'<article class="problem', h)
sols = re.findall(r'<details class="solution"', h)
print("problems", len(probs), "solutions", len(sols), "problems_without_solution", len(probs) - len(sols))
print("mathml_left", len(re.findall(r'<math\b', h)))
print("katex_html", h.count('class="katex"'))
print("img_data", h.count("data:image/png;base64,"))
print("img_non_data", len(re.findall(r'<img[^>]+src="(?!data:)', h)))
for k in ["教材例题", "课件例题", "课件习题", "作业题"]:
    print("label", k, h.count(k))
print("search_json", "const SEARCH_DATA" in h)
print("hwtag", h.count("hwtag"))
print("h3_group_titles", re.findall(r'<h3 class="group-title">([^<]+)</h3>', h)[:20])
arts = re.findall(r'<article class="problem.*?</article>', h, flags=re.S)
print("article_blocks", len(arts))
for a in arts:
    if '<details class="solution"' not in a:
        txt = re.sub('<[^>]+>', ' ', a)
        txt = re.sub(r'\s+', ' ', txt)
        print("NO_SOL:", txt[:600])
for m in re.finditer(r'class="[^"]*hwtag', h):
    s = h[max(0, m.start() - 120):m.start() + 80].replace("\n", " ")
    print("HWTAG_CTX:", s[:220])
