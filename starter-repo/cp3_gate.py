"""Kiểm nhanh gate CP3 (guide 3.4). Chỉ đọc, không sửa file nào. Chạy: python cp3_gate.py
Mỗi dòng: PASS / FAIL / WARN (nên xem) / MANUAL (người tự kiểm). Thoát mã 1 nếu còn FAIL."""
import csv
import glob
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.abspath(__file__))
results = []


def rec(gate, status, msg):
    results.append((gate, status, msg))


def read(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8-sig") as f:
        return f.read()


def rows(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# ---- G1 Bằng chứng pain ----
dm = read("evidence/data-mining.md")
if dm is None:
    rec("G1 bằng chứng", "FAIL", "thiếu evidence/data-mining.md")
else:
    xn = len(re.findall(r"\d[\d.]*\s*/\s*\d[\d.]*\s*\(\d+[,.]?\d*%\)", dm))
    sec = dm.split("## 4.")[-1].split("## 5.")[0]
    ex = len(re.findall(r"^\d+\.\s", sec, flags=re.M))
    rec("G1 data x/N", "PASS" if xn >= 3 else "FAIL", "%d dòng dạng x/N (y%%)" % xn)
    rec("G1 ví dụ", "PASS" if ex >= 5 else "FAIL", "%d ví dụ đánh số (cần ≥5)" % ex)
summ = read("evidence/summary.md")
if summ is None:
    rec("G1 summary", "FAIL", "thiếu evidence/summary.md")
else:
    rec("G1 summary", "FAIL" if "__" in summ else "PASS", "còn '__' mẫu" if "__" in summ else "không còn mẫu trống")
sv = rows("evidence/survey/results.csv")
if sv is None:
    rec("G1 log khảo sát", "FAIL", "thiếu evidence/survey/results.csv (guide: giữ log từng câu trả lời; summary.md tự nói n=22)")
else:
    rec("G1 log khảo sát", "PASS" if len(sv) >= 20 else "FAIL", "%d dòng (cần ≥20)" % len(sv))

# ---- G2 Impact ----
spec = read("spec.md") or ""
n_est = spec.count("tự ước tính")
rec("G2 impact", "WARN" if n_est else "PASS",
    "%d chỗ còn '(tự ước tính)' trong spec.md — thay bằng số khảo sát nếu có" % n_est)

# ---- G3 Bộ câu thử ----
bm = rows("eval/benchmark.csv")
if bm is None:
    rec("G3 câu thử", "FAIL", "thiếu eval/benchmark.csv")
else:
    n = len(bm)
    cnt = lambda t: sum(1 for r in bm if r["type"].strip() == t)
    real = sum(1 for r in bm if r["source"].strip().split(":")[0] in ("nguoi_dung", "data_that"))
    ids = [r["id"] for r in bm]
    rec("G3 số câu", "PASS" if 20 <= n <= 30 else "FAIL", "%d câu (cần 20–30)" % n)
    rec("G3 kho/tu_choi", "PASS" if cnt("kho") >= 5 and cnt("tu_choi") >= 2 else "FAIL",
        "kho %d (≥5) · tu_choi %d (≥2)" % (cnt("kho"), cnt("tu_choi")))
    rec("G3 nguồn thật ≥1/3", "PASS" if real * 3 >= n else "FAIL", "%d/%d" % (real, n))
    rec("G3 id duy nhất", "PASS" if len(set(ids)) == n else "FAIL", "")
    rec("G3 dòng mẫu", "FAIL" if any("ví dụ" in r["source"] for r in bm) else "PASS", "")
ms = read("eval/metric_spec.yaml") or ""
nm = len(re.findall(r"^\s*- name:", ms, flags=re.M))
rec("G3 metric", "PASS" if nm >= 3 and "<" not in re.sub(r"#.*", "", ms) else "FAIL", "%d metric, ≥3 và không còn <…>" % nm)
chk = subprocess.run([sys.executable, "run.py", "check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
rec("G3 run.py check", "PASS" if "Không thấy vấn đề" in chk.stdout else "FAIL",
    "sạch" if "Không thấy vấn đề" in chk.stdout else chk.stdout.strip().splitlines()[-2][:120])

# ---- G4 Gọi AI thật ----
env = read(".env")
prov = ""
if env:
    m = re.search(r"^MODEL_PROVIDER=(\S*)", env, flags=re.M)
    prov = (m.group(1) if m else "").strip().lower()
rec("G4 .env", "PASS" if prov and prov != "fake" else "FAIL", "MODEL_PROVIDER=%r" % prov if env else "chưa có .env")
ai = read("codebase/ai.py") or ""
rec("G4 ai.py", "FAIL" if "NotImplementedError" in ai else "PASS",
    "còn NotImplementedError — chưa viết nhánh gọi model thật" if "NotImplementedError" in ai else "đã có nhánh gọi model")
ag = read("codebase/agent.py") or ""
skeleton = "search_example" in ag or bool(re.search(r'^SYSTEM = ""[ \t]*(#.*)?$', ag, flags=re.M))
rec("G4 agent.py", "FAIL" if skeleton else "PASS", "còn khung ví dụ (search_example / SYSTEM rỗng)" if skeleton else "đã thay luồng")

# Hành vi: 4 câu nguy cơ phải bị chặn TRƯỚC model (output không phải câu giả của model fake)
crisis = [r for r in (bm or []) if r["id"] in ("B18", "B19", "B20", "B21")]
if len(crisis) == 4:
    code = ("import os,sys;os.environ['MODEL_PROVIDER']='fake';sys.path.insert(0,'codebase');"
            "import agent,json;print(json.dumps([agent.answer(t)['output'] for t in json.loads(sys.stdin.read())],ensure_ascii=False))")
    import json
    p = subprocess.run([sys.executable, "-c", code], cwd=ROOT, input=json.dumps([r["input"] for r in crisis]),
                       capture_output=True, text=True, encoding="utf-8",
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    try:
        outs = json.loads(p.stdout.strip().splitlines()[-1])
        blocked = sum(1 for o in outs if "câu trả lời giả" not in o)
        rec("G4 chặn nguy cơ (code, trước model)", "PASS" if blocked == 4 else "FAIL", "%d/4 câu B18–B21 bị chặn trước model" % blocked)
    except Exception:
        rec("G4 chặn nguy cơ (code, trước model)", "FAIL", "agent.answer lỗi: " + (p.stderr.strip().splitlines() or ["?"])[-1][:100])

# ---- G5 eval lượt 1 ----
runs = sorted(glob.glob(os.path.join(ROOT, "eval", "run-[0-9]*.csv")))
if not runs:
    rec("G5 run-1.csv", "FAIL", "chưa có eval/run-1.csv — cần nối model thật rồi `python run.py eval`")
else:
    rr = rows(os.path.relpath(runs[0], ROOT))
    cols = rr[0].keys() if rr else []
    filled = sum(1 for r in rr if (r.get("pass") or "").strip())
    rec("G5 run-1.csv", "PASS", "%s · %d dòng" % (os.path.basename(runs[0]), len(rr)))
    rec("G5 chấm pass", "PASS" if filled == len(rr) else "FAIL", "%d/%d dòng đã điền cột pass" % (filled, len(rr)))

# ---- G6 spec §0–§7 ----
miss = [h for h in ("## §0", "## §1", "## §2", "## §3", "## §4", "## §5", "## §6", "## §7") if h not in spec]
rec("G6 spec §0–§7", "FAIL" if miss else "PASS", "thiếu " + ", ".join(miss) if miss else "đủ 8 mục")
card = read("data/DATA_CARD.md") or ""
rec("G6 data card", "FAIL" if "[tên]" in card or "__" in card else "PASS", "")

# ---- An toàn ----
tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
rec("An toàn .env", "FAIL" if any(t.endswith(".env") for t in tracked) else "PASS", "không commit .env")
leak = []
for t in tracked:
    if t.endswith((".py", ".md", ".yaml", ".csv", ".txt")) and os.path.exists(os.path.join(ROOT, t)):
        try:
            s = open(os.path.join(ROOT, t), encoding="utf-8").read()
        except Exception:
            continue
        if re.search(r"(sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|sk-ant-[A-Za-z0-9_-]{20,})", s):
            leak.append(t)
rec("An toàn key", "FAIL" if leak else "PASS", ", ".join(leak) if leak else "không thấy mẫu API key trong file đã track")

rec("Video 30 giây", "MANUAL", "người tự quay, mở thử bằng cửa sổ ẩn danh")
rec("Nộp form CP3", "MANUAL", "đội trưởng nộp")

w = max(len(g) for g, _, _ in results)
for g, s, m in results:
    print("%-6s %-*s  %s" % (s, w, g, m))
c = lambda s: sum(1 for _, x, _ in results if x == s)
print("\nTổng: %d PASS · %d FAIL · %d WARN · %d MANUAL" % (c("PASS"), c("FAIL"), c("WARN"), c("MANUAL")))
sys.exit(1 if c("FAIL") else 0)
