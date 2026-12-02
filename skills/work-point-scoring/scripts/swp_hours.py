"""Step 4: convert SWP to hours. hours = ceil(SWP × k), k = median(LAB-1 hours / SWP) of the milestone stories.

Milestones are chosen before looking at hours (scores.json → hours.milestones); k is derived here,
never typed in. A per-task override (hours.overrides[task id] = {"hours", "reason"}) is the only
manual path, and more than 10 % overridden tasks means the scale itself needs another look.
"""
import math
import statistics

MAX_TASK_HOURS = 16  # plan: a task above 16 hours must be split
OVERRIDE_LIMIT = 0.10


def apply(scores, stories, lab1_md):
    """Write k, per-milestone ratios, task hours and story hours; return a list of problems."""
    cfg = scores.get("hours")
    if not cfg:
        return []
    story_swp = {s["id"]: s["swp"] for s in stories}
    for m in cfg["milestones"]:
        m["lab1_hours"] = round(lab1_md[m["lab1"]] * 8, 1)
        m["swp"] = story_swp[m["story"]]
        m["ratio"] = round(m["lab1_hours"] / m["swp"], 2)
    for m in cfg["excluded"]:
        m["ratio"] = round(lab1_md[m["lab1"]] * 8 / story_swp[m["story"]], 2)
    k = round(statistics.median(m["lab1_hours"] / m["swp"] for m in cfg["milestones"]), 2)
    cfg["k"] = k

    problems, overrides = [], cfg.get("overrides", {})
    for t in scores["tasks"]:
        t["hours"] = overrides[t["id"]]["hours"] if t["id"] in overrides else math.ceil(round(t["swp"] * k, 6))
        if t["hours"] > MAX_TASK_HOURS:
            problems.append(f"{t['id']}: {t['hours']} giờ > {MAX_TASK_HOURS} → tách task")
    if len(overrides) > OVERRIDE_LIMIT * len(scores["tasks"]):
        problems.append(f"{len(overrides)} task sửa giờ tay (> 10 %) → xem lại thang SWP")
    by_story = {}
    for t in scores["tasks"]:
        by_story[t["story"]] = by_story.get(t["story"], 0) + t["hours"]
    for s in stories:
        s["hours"] = by_story[s["id"]]
    return problems
