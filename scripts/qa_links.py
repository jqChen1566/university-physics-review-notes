import re, collections
p = r"D:\project2\01-008_physics-review-full\大学物理（全一册）期末复习资料\大学物理（全一册）期末复习资料.html"
h = open(p, encoding="utf-8").read()
ids = re.findall(r'\bid="([^"]+)"', h)
dup = [k for k, v in collections.Counter(ids).items() if v > 1]
print("ids", len(ids), "duplicates", len(dup), dup[:10])
hrefs = re.findall(r'href="#([^"]+)"', h)
missing = sorted(set(x for x in hrefs if x not in set(ids)))
print("anchor hrefs", len(hrefs), "missing targets", len(missing), missing[:20])
# search_data present and parseable line
m = re.search(r"const SEARCH_DATA = (\[.*?\]);\n", h, re.S)
print("search data chars", len(m.group(1)) if m else 0)
print("html closing", h.rstrip().endswith("</html>"))
