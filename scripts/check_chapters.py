import re, os, sys

ROOT = r"D:\project2\01-008_physics-review-full\latex\chapters"
EXPECTED_HW = {
    "01": ["1-8", "1-15", "1-19", "1-22", "1-26", "1-29", "1-31"],
    "02": ["2-6", "2-14", "2-18", "2-25"],
    "03": ["3-6", "3-14", "3-21", "3-25", "3-28", "3-32"],
    "04": ["4-10", "4-12", "4-14", "4-18", "4-24", "4-27", "4-32"],
    "05": ["5-11", "5-14", "5-16", "5-17", "5-24", "5-28", "5-31", "5-39"],
    "06": ["6-8", "6-15", "6-16", "6-22", "6-25", "6-28", "6-34"],
    "07": ["7-9", "7-13", "7-15", "7-17", "7-20", "7-29", "7-36", "7-37"],
    "08": ["8-6", "8-7", "8-13", "8-14", "8-19", "8-21", "8-25", "8-28"],
    "09": ["9-11", "9-13", "9-28", "9-31", "9-35", "9-41"],
    "10": ["10-11", "10-13", "10-14", "10-23", "10-27", "10-30"],
    "11": ["11-11", "11-12", "11-17", "11-18", "11-20", "11-26", "11-29", "11-30", "11-31", "11-38", "11-39"],
}

ok = True
for ch in [f"{i:02d}" for i in range(1, 12)]:
    path = os.path.join(ROOT, f"ch{ch}.tex")
    if not os.path.exists(path):
        print(f"ch{ch}: MISSING FILE")
        ok = False
        continue
    t = open(path, encoding="utf-8").read()
    exa = re.findall(r"\\exa\{([^}]+)\}", t)
    exac = re.findall(r"\\exac\{([^}]+)\}", t)
    xiti = re.findall(r"\\xiti\{([^}]+)\}", t)
    xitic = re.findall(r"\\xitic\{([^}]+)\}", t)
    hw = re.findall(r"\\xiti\{([^}]+)\}\\hwtag", t)
    hw_set = [x.strip() for x in hw]
    exp = EXPECTED_HW[ch]
    missing = [x for x in exp if x not in hw_set]
    extra = [x for x in hw_set if x not in exp]
    non_hw_xiti = [x for x in xiti if x not in hw_set]
    status = "OK" if not (missing or extra or non_hw_xiti) else "CHECK"
    if status != "OK":
        ok = False
    print(f"ch{ch}: {status} | 教材例题 {len(exa)} | 课件例题 {len(exac)} | 课件习题 {len(xitic)} | 作业题 {len(hw_set)}/{len(exp)}"
          + (f" | missing hw {missing}" if missing else "")
          + (f" | extra hw {extra}" if extra else "")
          + (f" | non-hw xiti {non_hw_xiti}" if non_hw_xiti else ""))
print("ALL OK" if ok else "SOME CHECK FAILED")
