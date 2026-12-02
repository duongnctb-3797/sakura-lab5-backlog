"""Fill the generated blocks of estimate.md (<!-- gen:NAME --> … <!-- /gen:NAME -->) from SWP scores.

Only the blocks are rewritten; hand-written text around them is kept.
"""
import re


def _review_text(r):
    if not r:
        return "—"
    change = f"{r['before']} → {r['after']}" if r.get("before") else r.get("after", "")
    text = f"{r['verdict']} {change}".strip()
    return text + (f" ({r['note']})" if r.get("note") else "")


def blocks(scores, stories, epic_tot, repo):
    tasks = scores["tasks"]
    totals = ["| Epic | Story | Task | SWP |", "| --- | --- | --- | --- |"]
    for epic in epic_tot:
        in_epic = [s for s in stories if s["epic"] == epic]
        totals.append(f"| **{epic}** | {len(in_epic)} | {sum(s['tasks'] for s in in_epic)} | **{epic_tot[epic]}** |")
        totals += [f"| | {s['id']} {s['title']} | {s['tasks']} | {s['swp']} |" for s in in_epic]
    totals.append(f"| **Tổng** | {len(stories)} | {len(tasks)} | **{sum(epic_tot.values())}** |")

    samples = ["| Task | Loại | S × C = SWP | Lý do Scope | Lý do Complexity | Leader review |",
               "| --- | --- | --- | --- | --- | --- |"]
    for s in (t for t in tasks if t["sample"]):
        link = f"[{s['id']}](https://github.com/{repo}/issues/{s['issue']})" if s.get("issue") else s["id"]
        samples.append(f"| {link} {'★ ' if s['star'] else ''}{s['title']} | {s['role']} | "
                       f"{s['scope']} × {s['complexity']} = **{s['swp']}** | {s['scope_reason']} | "
                       f"{s['complexity_reason']} | {_review_text(s.get('reviewed'))} |")
    changed = sum(1 for t in tasks if (t.get("reviewed") or {}).get("verdict") == "sửa")
    samples.append(f"\n{sum(t['sample'] for t in tasks)} task mẫu · {changed} sửa · "
                   f"còn lại đồng ý. Quy ước rút ra: xem mục 1.")
    return {"swp-totals": "\n".join(totals), "swp-samples": "\n".join(samples)}


def fill(path, named_blocks):
    """Replace each marked block; raise if a marker is missing so the file never silently drifts."""
    text = path.read_text(encoding="utf-8")
    for name, body in named_blocks.items():
        pattern = re.compile(rf"(<!-- gen:{name} -->\n).*?(<!-- /gen:{name} -->)", re.S)
        if not pattern.search(text):
            raise SystemExit(f"{path.name}: thiếu marker gen:{name}")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    path.write_text(text, encoding="utf-8")
