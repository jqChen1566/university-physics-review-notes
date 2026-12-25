import subprocess, sys, os, glob

ROOT = r"D:\project2\01-008_physics-review-full"
PDF_ROOT = os.path.join(ROOT, "work", "courseware_pdf")
MD_ROOT = os.path.join(ROOT, "work", "courseware_md")
CTL = r"D:/project/06-002_mineru-service/gateway/mineru_ctl.py"
API = "http://10.10.10.101:8000"

skip_groups = {"各章补充例题", "各章补充习题"}
groups = sorted(d for d in os.listdir(PDF_ROOT) if os.path.isdir(os.path.join(PDF_ROOT, d)))
if len(sys.argv) > 1:
    groups = [g for g in groups if g in sys.argv[1:]]

for g in groups:
    src_dir = os.path.join(PDF_ROOT, g)
    pdfs = sorted(glob.glob(os.path.join(src_dir, "*.pdf")))
    for pdf in pdfs:
        stem = os.path.splitext(os.path.basename(pdf))[0]
        out_dir = os.path.join(MD_ROOT, g, stem)
        md = os.path.join(out_dir, "markdown.md")
        if os.path.exists(md) and os.path.getsize(md) > 0:
            continue
        print(f"[OCR] {g}/{stem}", flush=True)
        cmd = [sys.executable, CTL, "parse", pdf, "-o", out_dir, "--api", API,
               "--tier", "standard", "--ocr-mode", "ocr", "--auto-load", "--timeout", "1200"]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(f"  rc={r.returncode} {r.stdout.strip()[-200:]} {r.stderr.strip()[-200:]}", flush=True)
