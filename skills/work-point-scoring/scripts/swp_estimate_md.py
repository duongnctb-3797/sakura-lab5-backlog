"""Fill the generated blocks of estimate.md (<!-- gen:NAME --> … <!-- /gen:NAME -->) from SWP scores.

Only the blocks are rewritten; hand-written text around them is kept.
"""
import re

SCOPE_CLASS = {1: "một mảnh nhỏ", 2: "một thành phần trọn", 3: "nhiều thành phần"}
COMPLEXITY_CLASS = {1: "CRUD / hiển thị", 2: "luật nghiệp vụ / trạng thái / quyền",
                    3: "khóa dòng / đồng thời / sổ số lượng / mất mạng"}


def _decision(task):
    """(Bạn chốt, Lý do) for a sample task; an agreed task states why the score was kept."""
    r = task.get("reviewed")
    if not r:
        return "chưa review", "—"
    if r["verdict"] == "đồng ý":
        keep = (f"Giữ: khớp thang (S{task['scope']} {SCOPE_CLASS[task['scope']]} · "
                f"C{task['complexity']} {COMPLEXITY_CLASS[task['complexity']]}); không lệch task cùng kiểu")
        return f"{task['scope']} × {task['complexity']} = **{task['swp']}** (giữ)", keep + (f". {r['note']}" if r.get("note") else "")
    before = f"{r['before']} → " if r.get("before") else ""
    return f"{before}{r['after']} ({r['verdict']})", r.get("note") or "—"


def blocks(scores, stories, epic_tot, repo):
    tasks = scores["tasks"]
    has_hours = "hours" in scores
    totals = ["| Epic / story | Số issue (task) | Tổng SWP | Tổng giờ | Ghi chú |", "| --- | --- | --- | --- | --- |"]
    for epic in epic_tot:
        in_epic = [s for s in stories if s["epic"] == epic]
        stars = sum(1 for t in tasks if t["epic"] == epic and t["star"])
        hours = sum(s["hours"] for s in in_epic) if has_hours else "—"
        totals.append(f"| **{epic}** | **{sum(s['tasks'] for s in in_epic)}** | **{epic_tot[epic]}** | **{hours}** | "
                      f"{len(in_epic)} story · {stars} task ràng buộc đặc thù (★) |")
        totals += [f"| {s['id']} {s['title']} | {s['tasks']} | {s['swp']} | {s['hours'] if has_hours else '—'} | |" for s in in_epic]
    all_h = sum(t["hours"] for t in tasks) if has_hours else "—"
    totals.append(f"| **Tổng** | **{len(tasks)}** | **{sum(epic_tot.values())}** | **{all_h}** | {len(stories)} story |")

    samples = ["| Issue | Loại | Skill chấm (Scope × Complexity → SWP) | Lý do skill chấm | Bạn chốt | Lý do |",
               "| --- | --- | --- | --- | --- | --- |"]
    for s in (t for t in tasks if t["sample"]):
        link = f"[{s['id']}](https://github.com/{repo}/issues/{s['issue']})" if s.get("issue") else s["id"]
        r = s.get("reviewed") or {}
        skill = r["before"] if r.get("before") else ("— (tách mới)" if r.get("verdict") == "tách mới"
                                                       else f"S{s['scope']} × C{s['complexity']} = {s['swp']}")
        decided, why = _decision(s)
        samples.append(f"| {link} {'★ ' if s['star'] else ''}{s['title']} | {s['role']} | {skill} | "
                       f"Scope: {s['scope_reason']} · Complexity: {s['complexity_reason']} | {decided} | {why} |")
    verdicts = [(t.get("reviewed") or {}).get("verdict") for t in tasks]
    samples.append(f"\n{sum(t['sample'] for t in tasks)} issue mẫu · {verdicts.count('sửa')} sửa + "
                   f"{verdicts.count('tách mới')} tách mới · còn lại giữ nguyên.")
    out = {"swp-totals": "\n".join(totals), "swp-samples": "\n".join(samples)}
    if has_hours:
        out.update(_hours_blocks(scores, stories, epic_tot))
    return out


def _pct(a, b):
    return f"{(a - b) / b * 100:+.0f} %" if b else "—"


def _why(s, milestones, k):
    """Reason for the LAB-1 gap: scope note when the scope differs, otherwise how the number arises."""
    if s["caveat"]:
        return s["caveat"].replace("Vì sao lệch: ", "")
    if s["id"] in milestones:
        return f"Story mốc quy giờ: giờ LAB-1 / SWP riêng = {milestones[s['id']]}, k = {k}"
    if abs(s["hours"] - s["lab1_hours"]) <= 0.1 * s["lab1_hours"]:
        return "Cùng phạm vi, chênh ≤ 10 %"
    return "Cùng phạm vi; LAB-1 nhân chồng hệ số bất định (suy luận, xem dưới bảng)"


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

    milestones = {m["story"]: m["ratio"] for m in cfg["milestones"]}
    cmp_rows = ["| Phần (epic / story) | Task LAB-1 | LAB-1 (giờ) | LAB-5 (giờ) | SWP | Chênh | Vì sao |",
                "| --- | --- | --- | --- | --- | --- | --- |"]
    for epic in epic_tot:
        in_epic = [s for s in stories if s["epic"] == epic]
        h5, h1 = sum(s["hours"] for s in in_epic), round(sum(s["lab1_hours"] for s in in_epic), 1)
        cmp_rows.append(f"| **{epic}** | | **{h1}** | **{h5}** | **{epic_tot[epic]}** | **{_pct(h5, h1)}** | Tổng các story bên dưới |")
        cmp_rows += [f"| {s['id']} | {', '.join(s['lab1'])} | {s['lab1_hours']} | {s['hours']} | {s['swp']} | "
                     f"{_pct(s['hours'], s['lab1_hours'])} | {_why(s, milestones, cfg['k'])} |" for s in in_epic]
    h1_all = round(sum(s["lab1_hours"] for s in stories), 1)
    cmp_rows.append(f"| **Tổng** | | **{h1_all}** | **{total_h}** | **{sum(epic_tot.values())}** | **{_pct(total_h, h1_all)}** | Xem dưới bảng |")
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
