"""Đếm các chỉ báo hành vi 'kẹt học' ở mức tổng hợp trên data/preclass/.

Chỉ dùng thư viện chuẩn Python để mọi thành viên và giám khảo chạy lại ra cùng con số.
Tuyệt đối không định danh, không xếp hạng cá nhân.

Cách chạy (từ thư mục starter-repo/):
    python evidence/count_stuck_signals.py
"""
import csv
import json
import os
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRECLASS = os.path.normpath(os.path.join(ROOT, "..", "data", "preclass"))


def read_csv(name):
    path = os.path.join(PRECLASS, name)
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def parse_json(raw):
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except ValueError:
        return {}


def main():
    learners = read_csv("learners.csv")
    events = read_csv("events.csv")
    answers = read_csv("answers.csv")
    chats = read_csv("chat.csv")
    completed = read_csv("completed_items.csv")

    all_learners = {r["hv"] for r in learners if r.get("hv")}
    active_learners = {r["hv"] for r in events if r.get("hv")}
    n_active = len(active_learners)

    # 1. Tập chỉ báo từ events.csv
    lab_opened_pairs = defaultdict(set)          # hv -> set(lab_key)
    lab_completed_ok = defaultdict(set)          # hv -> set(lab_key) where skipped != True
    lab_skipped_hv = set()
    quiz_skipped_hv = set()
    rewind_counts = Counter()                    # hv -> số lần tua ngược (to < from)
    chat_repeat_ask_hv = set()                   # hv có ask_count >= 2
    chat_any_hv = set()
    typing_started_hv = set()
    text_submitted_hv = set()
    text_deleted_counts = Counter()
    video_or_lecture_hv = set()

    sample_events_lab_skip = []
    sample_events_repeat_ask = []

    for e in events:
        hv = e.get("hv", "")
        if not hv:
            continue
        etype = e.get("type", "")
        data = parse_json(e.get("data", ""))

        if etype in ("lecture_opened", "video_opened"):
            video_or_lecture_hv.add(hv)

        elif etype == "lab_opened":
            lab_key = data.get("lab_key") or e.get("lesson_id") or "unknown"
            lab_opened_pairs[hv].add(lab_key)

        elif etype == "lab_completed":
            lab_key = data.get("lab_key") or e.get("lesson_id") or "unknown"
            if data.get("skipped") is True:
                lab_skipped_hv.add(hv)
                if len(sample_events_lab_skip) < 5:
                    sample_events_lab_skip.append((hv, lab_key, data.get("steps_done"), data.get("steps")))
            else:
                lab_completed_ok[hv].add(lab_key)

        elif etype == "quiz_item_dismissed":
            if data.get("skipped_stop") is True:
                quiz_skipped_hv.add(hv)

        elif etype == "video_seeked":
            fr = data.get("from")
            to = data.get("to")
            if isinstance(fr, (int, float)) and isinstance(to, (int, float)) and to < fr:
                rewind_counts[hv] += 1

        elif etype == "chat_sent":
            chat_any_hv.add(hv)
            ask_cnt = data.get("ask_count")
            if isinstance(ask_cnt, int) and ask_cnt >= 2:
                chat_repeat_ask_hv.add(hv)
                if len(sample_events_repeat_ask) < 5:
                    sample_events_repeat_ask.append((hv, e.get("ref_id"), ask_cnt, data.get("coach_state")))

        elif etype == "typing_started":
            typing_started_hv.add(hv)
        elif etype == "text_submitted":
            text_submitted_hv.add(hv)
        elif etype == "text_deleted":
            text_deleted_counts[hv] += 1

    # Lab mở nhưng không hoàn thành (chưa hoàn thành ok hoặc bấm bỏ qua)
    lab_opened_hv = set(lab_opened_pairs.keys())
    lab_unfinished_hv = set()
    for hv, labs in lab_opened_pairs.items():
        if labs - lab_completed_ok[hv]:
            lab_unfinished_hv.add(hv)
    lab_stuck_hv = lab_unfinished_hv | lab_skipped_hv

    # 2. Chỉ báo từ answers.csv
    first_try_wrong_hv = set()
    retry_hv = set()
    ans_any_hv = set()
    wrong_count_by_hv = Counter()
    for a in answers:
        hv = a.get("hv", "")
        if not hv:
            continue
        ans_any_hv.add(hv)
        lan = str(a.get("lan_thu", "")).strip()
        wc = str(a.get("was_correct", "")).strip()
        if lan == "1" and wc == "False":
            first_try_wrong_hv.add(hv)
            wrong_count_by_hv[hv] += 1
        try:
            if int(lan) >= 2:
                retry_hv.add(hv)
        except ValueError:
            pass

    # 3. Completed items
    completed_hv = {c["hv"] for c in completed if c.get("hv")}
    opened_but_zero_completed_hv = video_or_lecture_hv - completed_hv

    # 4. Tua ngược video nhiều (>= 3 lần)
    rewind_3plus_hv = {hv for hv, c in rewind_counts.items() if c >= 3}

    # 5. Bắt đầu gõ nhưng chưa từng gửi text_submitted
    typed_never_submitted_hv = typing_started_hv - text_submitted_hv

    # 6. Tổng hợp học viên có >= 1 hoặc >= 2 chỉ báo kẹt học cốt lõi
    core_signals = {
        "lab_stuck": lab_stuck_hv,
        "quiz_skipped": quiz_skipped_hv,
        "first_try_wrong": first_try_wrong_hv,
        "retry_answer": retry_hv,
        "rewind_3plus": rewind_3plus_hv,
        "chat_repeat_ask": chat_repeat_ask_hv,
        "opened_zero_completed": opened_but_zero_completed_hv,
    }
    signal_count_per_hv = Counter()
    for sset in core_signals.values():
        for hv in sset & active_learners:
            signal_count_per_hv[hv] += 1

    any_1plus_hv = {hv for hv, c in signal_count_per_hv.items() if c >= 1}
    any_2plus_hv = {hv for hv, c in signal_count_per_hv.items() if c >= 2}

    def pct(x, n):
        return f"{x}/{n} ({(x / n * 100):.1f}%)" if n else "0/0 (0.0%)"

    print("=== TONG HOP DATA PRECLASS ===")
    print(f"Tong tai khoan (learners.csv): {len(all_learners)}")
    print(f"Mau so chinh - hoc vien co hoat dong (events.csv): {n_active}")
    print(f"So dong: events={len(events)}, answers={len(answers)}, chat={len(chats)}, completed_items={len(completed)}")
    print()
    print("--- CHI BAO HANH VI KET HOC (tren mau so N = 436 hoc vien co hoat dong) ---")
    print(f"1. Mo bai/video nhung chua hoan thanh muc nao (0 completed_items): {pct(len(opened_but_zero_completed_hv & active_learners), n_active)}")
    print(f"2. Bo qua cau hoi giua video (quiz_item_dismissed skipped_stop=true): {pct(len(quiz_skipped_hv & active_learners), n_active)}")
    print(f"3. Tra loi sai o lan dau (answers.csv lan_thu=1, was_correct=False): {pct(len(first_try_wrong_hv & active_learners), n_active)} (tren {len(ans_any_hv)} HV co tra loi: {pct(len(first_try_wrong_hv), len(ans_any_hv))})")
    print(f"4. Phai lam lai cau hoi/thuc hanh (lan_thu >= 2): {pct(len(retry_hv & active_learners), n_active)} (tren {len(ans_any_hv)} HV co tra loi: {pct(len(retry_hv), len(ans_any_hv))})")
    print(f"5. Tua nguoc video >= 3 lan (video_seeked to < from): {pct(len(rewind_3plus_hv & active_learners), n_active)}")
    print(f"6. Mo mini lab nhung bo do hoac bam bo qua: {pct(len(lab_stuck_hv & active_learners), n_active)} (tren {len(lab_opened_hv)} HV co mo lab: {pct(len(lab_stuck_hv & lab_opened_hv), len(lab_opened_hv))})")
    print(f"   - Trong do bam bo qua lab (skipped=true): {pct(len(lab_skipped_hv & active_learners), n_active)} (tren {len(lab_opened_hv)} HV mo lab: {pct(len(lab_skipped_hv), len(lab_opened_hv))})")
    print(f"7. Hoi tro giang AI (chat_sent >= 1): {pct(len(chat_any_hv & active_learners), n_active)}")
    print(f"   - Hoi lap lai cung 1 cau/muc (ask_count >= 2): {pct(len(chat_repeat_ask_hv & active_learners), n_active)} (tren {len(chat_any_hv)} HV co chat: {pct(len(chat_repeat_ask_hv), len(chat_any_hv))})")
    print(f"8. Bat dau go (typing_started) nhung khong gui (text_submitted=0): {pct(len(typed_never_submitted_hv & active_learners), n_active)} (tren {len(typing_started_hv)} HV co go: {pct(len(typed_never_submitted_hv), len(typing_started_hv))})")
    print()
    print("--- TONG HOP KET HOP ---")
    print(f"Co it nhat 1 chi bao ket hoc: {pct(len(any_1plus_hv), n_active)}")
    print(f"Co it nhat 2 chi bao ket hoc: {pct(len(any_2plus_hv), n_active)}")
    print()
    print("--- VI DU AN DANH (KHONG DOAN AI LA AI) ---")
    print("Mau lab_completed skipped=true (hv, lab_key, steps_done, steps):", sample_events_lab_skip[:3])
    print("Mau chat_sent ask_count>=2 (hv, ref_id, ask_count, coach_state):", sample_events_repeat_ask[:3])
    top_multi = sorted(
        [(hv, signal_count_per_hv[hv], wrong_count_by_hv[hv], rewind_counts[hv]) for hv in any_2plus_hv],
        key=lambda x: (-x[1], x[0]),
    )[:5]
    print("Mau 5 HV co nhieu chi bao dong thoi (hv, so_chi_bao, sai_lan_1, so_lan_tua_nguoc):", top_multi)


if __name__ == "__main__":
    main()
