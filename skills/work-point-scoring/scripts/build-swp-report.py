"""Build the SWP report from swp-report/scores.json (AI / Leader scores) + backlog/*.json.

Computes SWP = scope × complexity, story / epic totals, flags (split rules, LAB-1 comparison),
picks the Leader review sample, writes computed fields back into scores.json, renders
swp-report/index.html (self-contained, works offline) and fills the gen blocks of estimate.md.
Usage (repo root): python -I skills/work-point-scoring/scripts/build-swp-report.py
"""
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / "scripts")]
import backlog_common as bc  # noqa: E402
import swp_estimate_md  # noqa: E402
import swp_hours  # noqa: E402
import swp_report_html  # noqa: E402

REPORT = ROOT / "swp-report"
LAB1_FLAG_FACTOR = 2.0  # story hours/SWP more than 2× or less than ½× the median → flag


def load():
    scores = json.loads((REPORT / "scores.json").read_text(encoding="utf-8"))
    lab1 = json.loads((REPORT / "lab1-reference.json").read_text(encoding="utf-8"))
    return scores, lab1, *bc.load_backlog()


def score_tasks(scores, epics):
    """Validate and enrich each scored task; return {task id: score dict} in backlog order."""
    by_id = {s["id"]: s for s in scores["tasks"]}
    problems, ordered = [], {}
    for epic, story, role, task in bc.iter_tasks(epics):
        s = by_id.pop(task["id"], None)
        if s is None:
            problems.append(f"{task['id']}: chưa chấm")
            continue
        if s["scope"] not in (1, 2, 3) or s["complexity"] not in (1, 2, 3):
            problems.append(f"{task['id']}: S / C phải trong 1–3")
        s.update(title=task["title"], epic=epic["id"], story=story["id"], role=role, star=bool(task.get("star")),
                 issue=task.get("issue"), swp=s["scope"] * s["complexity"])
        flags = set(s.get("flags", []))
        if s["swp"] == 9 and "bat-tach" not in flags:
            problems.append(f"{task['id']}: SWP 9 phải gắn cờ bat-tach")
        if s["swp"] == 6 and not s.get("flag_note"):
            problems.append(f"{task['id']}: SWP 6 phải ghi vì sao giữ (flag_note)")
        ordered[task["id"]] = s
    problems += [f"{tid}: có điểm nhưng không có trong backlog" for tid in by_id]
    return ordered, problems


def totals(epics, scored):
    stories = []
    for epic, story in bc.iter_stories(epics):
        ids = [t["id"] for g in story["groups"] for t in g["tasks"]]
        stories.append({"epic": epic["id"], "id": story["id"], "title": story["title"],
                        "tasks": len(ids), "swp": sum(scored[i]["swp"] for i in ids), "lab1": story["lab1"]})
    epic_tot = {e["id"]: sum(s["swp"] for s in stories if s["epic"] == e["id"]) for e in epics}
    return stories, epic_tot


def compare_lab1(stories, lab1):
    """Story-level ratio LAB-1 hours / SWP; flag stories far from the median (no k is derived here)."""
    for s in stories:
        md = sum(lab1["md"].get(code, 0) for code in s["lab1"])
        s["lab1_hours"] = round(md * 8, 1)
        s["ratio"] = round(s["lab1_hours"] / s["swp"], 2) if s["swp"] else None
    median = statistics.median(s["ratio"] for s in stories if s["ratio"])
    for s in stories:
        r = s["ratio"]
        s["lab1_flag"] = bool(r and (r > median * LAB1_FLAG_FACTOR or r < median / LAB1_FLAG_FACTOR))
        notes = [lab1["caveats"][c] for c in s["lab1"] if c in lab1["caveats"]]
        notes += [lab1.get("story_notes", {})[s["id"]]] if s["id"] in lab1.get("story_notes", {}) else []
        s["caveat"] = "; ".join(notes)
        if s["lab1_flag"] and s["id"] not in lab1.get("story_notes", {}):
            print(f"! {s['id']} lệch LAB-1 nhưng chưa có giải thích trong lab1-reference.json story_notes")
    return median


def pick_sample(scored, stories):
    """Plan 3.4: every ★ task, every cross-check / split flag, top and bottom SWP, ≥ 2 per epic."""
    flagged_stories = {s["id"] for s in stories if s["lab1_flag"]}
    picked = {tid for tid, s in scored.items()
              if s["star"] or s.get("reviewed") or {"lech-cung-kieu", "bat-tach"} & set(s.get("flags", []))}
    ranked = sorted(scored.values(), key=lambda s: s["swp"])
    picked |= {ranked[0]["id"], ranked[-1]["id"]}
    for story_id in flagged_stories:  # one task (highest SWP) from each LAB-1-flagged story
        picked.add(max((s for s in scored.values() if s["story"] == story_id), key=lambda s: s["swp"])["id"])
    for epic in {s["epic"] for s in scored.values()}:
        in_epic = sorted((s for s in scored.values() if s["epic"] == epic), key=lambda s: -s["swp"])
        for s in in_epic:
            if sum(1 for t in picked if scored[t]["epic"] == epic) >= 2:
                break
            picked.add(s["id"])
    for tid, s in scored.items():
        s["sample"] = tid in picked
        s.setdefault("reviewed", None)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    scores, lab1, meta, epics = load()
    scored, problems = score_tasks(scores, epics)
    if problems:
        sys.exit("Lỗi chấm điểm:\n - " + "\n - ".join(problems))
    stories, epic_tot = totals(epics, scored)
    median = compare_lab1(stories, lab1)
    pick_sample(scored, stories)
    scores["tasks"] = list(scored.values())
    problems = swp_hours.apply(scores, stories, lab1["md"])
    if problems:
        sys.exit("Lỗi quy giờ:\n - " + "\n - ".join(problems))
    (REPORT / "scores.json").write_text(json.dumps(scores, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    html = swp_report_html.render(scores, stories, epic_tot, median, LAB1_FLAG_FACTOR, meta["github"]["repo"])
    (REPORT / "index.html").write_text(html, encoding="utf-8")
    swp_estimate_md.fill(ROOT / "estimate.md", swp_estimate_md.blocks(scores, stories, epic_tot, meta["github"]["repo"]))
    dist = {v: sum(1 for s in scored.values() if s["swp"] == v) for v in (1, 2, 3, 4, 6, 9)}
    print(f"OK: {len(scored)} task · tổng SWP {sum(epic_tot.values())} · {epic_tot} · phân bố {dist} · "
          f"mẫu {sum(s['sample'] for s in scored.values())} · story lệch LAB-1 "
          f"{[s['id'] for s in stories if s['lab1_flag']]}")
    if "hours" in scores:
        print(f"Quy giờ: k = {scores['hours']['k']} · tổng {sum(t['hours'] for t in scores['tasks'])} giờ")


if __name__ == "__main__":
    main()
