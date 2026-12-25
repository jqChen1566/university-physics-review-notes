import os, shutil

MD_ROOT = r"D:\project2\01-008_physics-review-full\work\courseware_md"

moved = 0
for g in os.listdir(MD_ROOT):
    gdir = os.path.join(MD_ROOT, g)
    if not os.path.isdir(gdir):
        continue
    for stem in os.listdir(gdir):
        parent = os.path.join(gdir, stem)
        nested = os.path.join(parent, stem)
        if os.path.isdir(nested) and os.path.exists(os.path.join(nested, "markdown.md")):
            for item in os.listdir(nested):
                src = os.path.join(nested, item)
                dst = os.path.join(parent, item)
                if os.path.isdir(src):
                    if os.path.exists(dst):
                        shutil.rmtree(dst)
                    shutil.move(src, dst)
                else:
                    shutil.move(src, dst)
            os.rmdir(nested)
            moved += 1
print("flattened:", moved)
