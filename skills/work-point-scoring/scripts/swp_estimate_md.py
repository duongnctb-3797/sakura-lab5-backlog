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
    out = {"swp-totals": "\n".join(totals), "swp-samples": "\n".join(samples)}
    if "hours" in scores:
        out.update(_hours_blocks(scores, stories, epic_tot))
    return out


def _pct(a, b):
    return f"{(a - b) / b * 100:+.0f} %" if b else "—"


def _hours_blocks(scores, stories, epic_tot):
    cfg = scores["hours"]
    k_rows = ["| Story LAB-5 | Task LAB-1 | Giờ LAB-1 | SWP | Giờ / SWP | Dùng |", "| --- | --- | --- | --- | --- | --- |"]
    k_rows += [f"| {m['story']} | {m['lab1']} | {m['lab1_hours']} | {m['swp']} | {m['ratio']} | mốc |" for m in cfg["milestones"]]
    k_rows += [f"| {m['story']} | {m['lab1']} | — | — | {m['ratio']} | bỏ: {m['reason']} |" for m in cfg["excluded"]]
    total_h = sum(t["hours"] for t in scores["tasks"])
    dist = {}
    for t in scores["tasks"]:
        dist[t["hours"]] = dist.get(t["hours"], 0) + 1
    k_rows.append(f"\n**k = {cfg['k']} giờ / SWP** (trung vị {len(cfg['milestones'])} mốc) → tổng **{total_h} giờ** "
                  f"(≈ {total_h / 8:.1f} người-ngày). Giờ / task: "
                  + " · ".join(f"{h} giờ × {n}" for h, n in sorted(dist.items()))
                  + f". Sửa giờ tay: {len(cfg.get('overrides', {}))} task.")

    cmp_rows = ["| Epic / story | SWP | Giờ LAB-5 | Task LAB-1 | Giờ LAB-1 | Chênh | Ghi chú |",
                "| --- | --- | --- | --- | --- | --- | --- |"]
    for epic in epic_tot:
        in_epic = [s for s in stories if s["epic"] == epic]
        h5, h1 = sum(s["hours"] for s in in_epic), round(sum(s["lab1_hours"] for s in in_epic), 1)
        cmp_rows.append(f"| **{epic}** | **{epic_tot[epic]}** | **{h5}** | | **{h1}** | **{_pct(h5, h1)}** | |")
        cmp_rows += [f"| {s['id']} | {s['swp']} | {s['hours']} | {', '.join(s['lab1'])} | {s['lab1_hours']} | "
                     f"{_pct(s['hours'], s['lab1_hours'])} | {s['caveat']} |" for s in in_epic]
    h1_all = round(sum(s["lab1_hours"] for s in stories), 1)
    cmp_rows.append(f"| **Tổng** | **{sum(epic_tot.values())}** | **{total_h}** | | **{h1_all}** | **{_pct(total_h, h1_all)}** | |")
    return {"hours-k": "\n".join(k_rows), "hours-compare": "\n".join(cmp_rows)}


def fill(path, named_blocks):
    """Replace each marked block; raise if a marker is missing so the file never silently drifts."""
    text = path.read_text(encoding="utf-8")
    for name, body in named_blocks.items():
        pattern = re.compile(rf"(<!-- gen:{name} -->\n).*?(<!-- /gen:{name} -->)", re.S)
        if not pattern.search(text):
            raise SystemExit(f"{path.name}: thiếu marker gen:{name}")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    path.write_text(text, encoding="utf-8")
