"""Build the "Spec → issue" table of task-breakdown.md: each LAB-4 spec file → epics, story issues, and the
parts of that spec that did not become an issue (not_issue entries whose `spec` names it).

A task belongs to a spec file through its `screens` (screen spec + detail design) or the first word of
each `spec` reference (data-model, _common, ADR-…, …). References that are not LAB-4 spec files
(story AC, LAB-1 screen-list, open-question codes) are ignored here.
"""
SCREENS = ["SC-LOT-01", "SC-LOT-02", "SC-LOT-03", "SC-TRD-01", "SC-TRD-02", "SC-TRD-03", "SC-TRD-04"]
SHARED = {"_common": "spec/screens/_common.md, _messages.md", "data-model": "spec/system/data-model.md",
          "permissions-matrix": "spec/system/permissions-matrix.md", "architecture": "spec/system/architecture.md",
          "PREMISE": "spec/PREMISE.md"}
ADRS = [f"ADR-000{i}" for i in range(1, 9)]


def _spec_keys(task):
    return set(task.get("screens", [])) | {ref.split()[0] for ref in task.get("spec", [])}


def rows(meta, epics, iter_tasks):
    """Markdown table lines. iter_tasks = backlog_common.iter_tasks (yields epic, story, role, task)."""
    repo = meta["github"]["repo"]
    by_spec = {}
    for epic, story, _, task in iter_tasks(epics):
        for key in _spec_keys(task):
            by_spec.setdefault(key, {}).setdefault(story["id"], {"epic": epic["id"], "issue": story.get("issue"), "n": 0})
            by_spec[key][story["id"]]["n"] += 1
    ni_by_spec = {}
    for ni in meta["not_issue"]:
        for key in ni.get("spec") or ["(ngoài)"]:
            ni_by_spec.setdefault(key, []).append(ni)

    out = ["| Spec | Epic | Issue (story → số task) | Phần spec chưa thành issue và vì sao |", "| --- | --- | --- | --- |"]
    for key in SCREENS + list(SHARED) + ADRS:
        stories = by_spec.get(key, {})
        label = f"{key} ({SHARED[key]})" if key in SHARED else key
        epics_txt = ", ".join(dict.fromkeys(s["epic"] for s in stories.values())) or "—"
        issues = ", ".join(f"[#{s['issue']}](https://github.com/{repo}/issues/{s['issue']}) {sid} ({s['n']})"
                           for sid, s in stories.items()) or "—"
        out.append(f"| {label} | {epics_txt} | {issues} | {_ni_text(ni_by_spec.get(key, []))} |")
    out.append(f"| Ngoài spec LAB-4 (màn / việc chưa thiết kế) | — | — | {_ni_text(ni_by_spec.get('(ngoài)', []))} |")
    return out


def _ni_text(nis):
    return "<br>".join(f"{n['id']} {n['what']}: {n['why']}" for n in nis) or "Không"
