"""Check backlog/*.json: IDs, dependencies, and 'nothing missed' coverage in 4 dimensions.

Dimensions: (1) screen-spec items of the 7 screens, (2) features, (3) LAB-1 tasks,
(4) 'Việc LAB-5' rows of detail-design §4 (+ _common §6.6 gaps, data-model D/G).
Every item must be covered by a task or listed in meta.not_issue.
Usage: python -I scripts/check-backlog-coverage.py   (exit 1 when a problem is found)
"""

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog_common as bc  # noqa: E402


def check_structure(epics):
    problems, task_ids = [], set()
    for _, story in bc.iter_stories(epics):
        prefix = bc.story_task_prefix(story["id"])
        roles = [g["role"] for g in story["groups"]]
        if roles != sorted(roles, key=bc.ROLE_ORDER.index):
            problems.append(f"{story['id']}: thứ tự nhóm phải BE → FE → QA → Infra, đang là {roles}")
        story_ids = [t["id"] for g in story["groups"] for t in g["tasks"]]
        for tid in story_ids:
            if tid in task_ids:
                problems.append(f"Trùng mã task {tid}")
            task_ids.add(tid)
        # Numbers must be 01..N with no gap; order may differ: a task split off after issues were
        # created gets the next free number at the end of the story so existing IDs never change.
        expected = {f"{prefix}{n:02d}" for n in range(1, len(story_ids) + 1)}
        if set(story_ids) != expected:
            problems.append(f"{story['id']}: mã task phải đủ {prefix}01..{len(story_ids):02d}, "
                            f"thừa {sorted(set(story_ids) - expected)}, thiếu {sorted(expected - set(story_ids))}")
    deps = {t["id"]: t.get("dep", []) for *_, t in bc.iter_tasks(epics)}
    for tid, task_deps in deps.items():
        for dep in task_deps:
            if dep not in task_ids:
                problems.append(f"{tid}: phụ thuộc {dep} không tồn tại")
    problems += [f"Vòng phụ thuộc: {' → '.join(c)}" for c in _find_cycles(deps)]
    return problems


def _find_cycles(deps):
    """Depth-first search; return one path per back edge found."""
    state, cycles = {}, []

    def visit(node, path):
        state[node] = "open"
        for nxt in deps.get(node, []):
            if state.get(nxt) == "open":
                cycles.append(path[path.index(nxt):] + [nxt] if nxt in path else [node, nxt])
            elif nxt in deps and nxt not in state:
                visit(nxt, path + [nxt])
        state[node] = "done"

    for node in deps:
        if node not in state:
            visit(node, [node])
    return cycles


def coverage(meta, epics):
    """Return dict dimension -> {key: [covering task / story / NI ids]} plus problems."""
    cov = {k: defaultdict(list) for k in ("lab5", "features", "lab1", "data_model", "items")}
    problems = []
    lab5_rows = {**bc.parse_lab5_rows(), **bc.parse_common_gaps()}
    screen_items = bc.parse_screen_items()

    for _, story, _, task in bc.iter_tasks(epics):
        for ref in task.get("lab5", []):
            if ref not in lab5_rows:
                problems.append(f"{task['id']}: dòng LAB-5 '{ref}' không có trong spec")
            cov["lab5"][ref].append(task["id"])
        for ref in task.get("dg", []):
            cov["data_model"][ref].append(task["id"])
        for screen, spec in task.get("items", {}).items():
            bases = bc.expand_item_spec(spec)
            if screen not in screen_items:
                problems.append(f"{task['id']}: màn '{screen}' không có screen spec")
                continue
            stray = bases - {bc.item_base(i) for i in screen_items[screen]}
            if stray:
                problems.append(f"{task['id']}: item {sorted(stray)} không có trong {screen}")
            for item in screen_items[screen]:
                if bc.item_base(item) in bases:
                    cov["items"][f"{screen} #{item}"].append(task["id"])
    for _, story in bc.iter_stories(epics):
        for ref in story.get("features", []):
            cov["features"][ref].append(story["id"])
        for ref in story.get("lab1", []):
            cov["lab1"][ref].append(story["id"])
    for ni in meta["not_issue"]:
        for key, dim in (("lab5", "lab5"), ("features", "features"), ("lab1", "lab1"), ("dg", "data_model")):
            for ref in ni.get(key, []):
                cov[dim][ref].append(ni["id"])

    universe = meta["check_universe"]
    expected = {
        "lab5": list(lab5_rows),
        "features": universe["features"],
        "lab1": universe["lab1"],
        "data_model": universe["data_model"],
        "items": [f"{s} #{i}" for s, items in screen_items.items() for i in items],
    }
    for dim, keys in expected.items():
        missing = [k for k in keys if k not in cov[dim]]
        if missing:
            problems.append(f"[{dim}] chưa có task / NI: {', '.join(missing)}")
        unknown = [k for k in cov[dim] if k not in keys]
        if unknown:
            problems.append(f"[{dim}] mã lạ (không có trong tập đối chiếu): {', '.join(unknown)}")
    return cov, expected, problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows console is cp1252; -I ignores PYTHONIOENCODING
    meta, epics = bc.load_backlog()
    problems = check_structure(epics)
    cov, expected, cov_problems = coverage(meta, epics)
    problems += cov_problems
    tasks = list(bc.iter_tasks(epics))
    stories = list(bc.iter_stories(epics))
    groups = sum(len(s["groups"]) for _, s in stories)
    print(f"Epic {len(epics)} · story {len(stories)} · nhóm {groups} · task {len(tasks)} "
          f"· ★ {sum(1 for *_, t in tasks if t.get('star'))}")
    for dim, keys in expected.items():
        owners = [cov[dim].get(k, []) for k in keys]
        in_backlog = sum(1 for o in owners if any(not x.startswith("NI-") for x in o))
        only_ni = sum(1 for o in owners if o and all(x.startswith("NI-") for x in o))
        print(f"  {dim:<11} {len(keys):>4} mục · {in_backlog} trong backlog · {only_ni} chưa thành issue")
    if problems:
        print("\nVẤN ĐỀ:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("OK: không sót, mã và phụ thuộc hợp lệ.")


if __name__ == "__main__":
    main()
