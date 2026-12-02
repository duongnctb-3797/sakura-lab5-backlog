"""Simulate one sprint day by day from backlog + estimated hours, then write the log, burndown and report blocks.

Two runs of the same scheduler:
  1. planning — estimated hours only, whole backlog; tasks that finish inside the sprint become the commitment;
  2. actual    — committed tasks only, with progress/sprint-N-plan.json → deviations applied
                 (actual_hours: real effort; blocked_from: no progress from that day on).
Each person works in 1-hour slots (hours_per_day × participation per working day) on their own tasks,
keeping the task in progress first, otherwise the first ready task in story_priority order. A task is
ready when all its dependencies are done (a dependency finished this hour unblocks the next hour).
fe_api_contract_first: FE tasks ignore dependencies on BE tasks (screens are built against the API
contract of the detail design with mock data; real integration is checked by the story's QA task,
which waits for every dev task of its story). qa_test_design_share: share of a QA task (test design
from the spec) that may be done before its dependencies are done; running the tests waits. Output: progress/sprint-N-log.json, burndown SVG, and the
<!-- gen:… --> blocks of progress-report.md (when the file exists).
Usage (repo root): python -I scripts/simulate-sprint.py [progress/sprint-1-plan.json]
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog_common as bc  # noqa: E402
import sprint_report_render as render  # noqa: E402

EPS = 1e-9


def workdays(start, end):
    d, out = dt.date.fromisoformat(start), []
    while d <= dt.date.fromisoformat(end):
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def load_tasks(cfg):
    """Tasks in work order (story_priority, then backlog order) with person, estimate and deps."""
    _, epics = bc.load_backlog()
    scores = {t["id"]: t for t in json.loads((bc.ROOT / "swp-report" / "scores.json").read_text(encoding="utf-8"))["tasks"]}
    rank = {sid: i for i, sid in enumerate(cfg["story_priority"])}
    role_of = {task["id"]: role for _, _, role, task in bc.iter_tasks(epics)}
    tasks = []
    for _, story, role, task in bc.iter_tasks(epics):
        group = next(g for g in story["groups"] if g["role"] == role)
        deps = task.get("dep", [])
        if cfg.get("fe_api_contract_first") and role == "FE":
            deps = [d for d in deps if role_of[d] != "BE"]
        if role == "QA":  # a story test needs every dev task of its story, not only the ones listed
            own = [t["id"] for g in story["groups"] if g["role"] != "QA" for t in g["tasks"]]
            deps = list(dict.fromkeys(deps + own))
        tasks.append({"id": task["id"], "title": task["title"], "story": story["id"], "person": group["assignee"],
                      "role": role, "issue": task.get("issue"), "item": task.get("item"),
                      "est": scores[task["id"]]["hours"], "deps": deps, "rank": rank[story["id"]]})
    return sorted(tasks, key=lambda t: t["rank"])  # stable: keeps backlog order inside a story


def run(tasks, days, cfg, deviations, burn_ids=None):
    """Hourly scheduler. Returns per-task state and remaining hours after each day (index 0 = start).

    burn_ids: tasks counted in the burndown (default all); planned partial work outside the commitment is not.
    """
    total = {t["id"]: deviations.get(t["id"], {}).get("actual_hours", t["est"]) for t in tasks}
    blocked_from = {tid: d["blocked_from"] for tid, d in deviations.items() if "blocked_from" in d}
    state = {t["id"]: {"worked": 0.0, "start": None, "done": None} for t in tasks}

    def remaining(t):
        s = state[t["id"]]
        if s["done"] is not None:
            return 0.0
        # Until the estimate is used up the team reports estimate − spent; after that the overrun is visible.
        return t["est"] - s["worked"] if s["worked"] < t["est"] else total[t["id"]] - s["worked"]

    burn = [t for t in tasks if burn_ids is None or t["id"] in burn_ids]
    burndown = [sum(t["est"] for t in burn)]
    mine = {p: [t for t in tasks if t["person"] == p] for p in cfg["participation"]}
    qa_early = cfg.get("qa_test_design_share", 0)  # QA may write test cases from spec before the story is done
    for i, day in enumerate(days):
        for _ in range(cfg["hours_per_day"]):  # 1-hour slots: a dependency finished this hour unblocks the next hour
            done_now = {tid for tid, s in state.items() if s["done"] is not None}
            for person, share in cfg["participation"].items():
                ready = [t for t in mine[person] if state[t["id"]]["done"] is None
                         and not (t["id"] in blocked_from and day >= blocked_from[t["id"]])
                         and (all(d in done_now for d in t["deps"])
                              or t["role"] == "QA" and state[t["id"]]["worked"] < qa_early * total[t["id"]] - EPS)]
                if not ready:
                    continue
                task = next((t for t in ready if state[t["id"]]["worked"] > 0), ready[0])
                s = state[task["id"]]
                s["worked"] += min(share, total[task["id"]] - s["worked"])
                s["start"] = s["start"] if s["start"] is not None else i
                if s["worked"] >= total[task["id"]] - EPS:
                    s["done"] = i
        burndown.append(round(sum(remaining(t) for t in burn), 1))
    return state, burndown, total


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    plan_path = bc.ROOT / (sys.argv[1] if len(sys.argv) > 1 else "progress/sprint-1-plan.json")
    cfg = json.loads(plan_path.read_text(encoding="utf-8"))
    days = workdays(cfg["start"], cfg["end"])
    tasks = load_tasks(cfg)

    planned, _, _ = run(tasks, days, cfg, {})
    committed = [t for t in tasks if planned[t["id"]]["done"] is not None]
    # Planned partial work: QA test design from the spec, FE tasks started near the end; finished next sprint.
    partial = [t for t in tasks if planned[t["id"]]["done"] is None and planned[t["id"]]["worked"] > 0]
    unknown = set(cfg["deviations"]) - {t["id"] for t in committed}
    if unknown:
        sys.exit(f"Task lệch không nằm trong cam kết: {sorted(unknown)}")
    commit_ids = {t["id"] for t in committed}
    state, burndown, total = run(committed + partial, days, cfg, cfg["deviations"], burn_ids=commit_ids)

    log = {"sprint": cfg["sprint"], "start": cfg["start"], "end": cfg["end"], "days": days,
           "capacity_hours": round(len(days) * cfg["hours_per_day"] * sum(cfg["participation"].values()), 1),
           "committed_hours": sum(t["est"] for t in committed), "burndown": burndown, "tasks": []}
    for t in committed + partial:
        s, dev = state[t["id"]], cfg["deviations"].get(t["id"], {})
        p_done = planned[t["id"]]["done"]
        status = "Done" if s["done"] is not None else "In Progress" if s["worked"] > 0 else "Todo"
        log["tasks"].append({**{k: t[k] for k in ("id", "title", "story", "person", "role", "issue", "item", "est")},
                             "actual_total": total[t["id"]], "worked": round(s["worked"], 1),
                             "start_day": days[s["start"]] if s["start"] is not None else None,
                             "done_day": days[s["done"]] if s["done"] is not None else None,
                             "planned_done_day": days[p_done] if p_done is not None else None,
                             "scope": "commit" if t["id"] in commit_ids else "partial", "status": status, "blocked": "blocked_from" in dev, "deviation": dev.get("reason", "")})
    out = plan_path.with_name(plan_path.name.replace("-plan", "-log"))
    out.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    render.write_all(log, cfg, plan_path.parent, bc.ROOT / "progress-report.md")
    by_status = {st: sum(1 for t in log["tasks"] if t["status"] == st) for st in ("Done", "In Progress", "Todo")}
    print(f"OK: {cfg['sprint']} {days[0]} → {days[-1]} · sức chứa {log['capacity_hours']} giờ · cam kết "
          f"{len(committed)} task / {log['committed_hours']} giờ · làm dở có chủ đích {len(partial)} task / "
          f"{sum(t['worked'] for t in log['tasks'] if t['scope'] == 'partial'):g} giờ · cuối sprint {by_status} · "
          f"còn {burndown[-1]} giờ · {out.relative_to(bc.ROOT)}")


if __name__ == "__main__":
    main()
