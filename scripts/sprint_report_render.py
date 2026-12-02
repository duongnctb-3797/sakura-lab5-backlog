"""Render a simulated sprint log: burndown SVG (no plotting library needed) and the gen blocks of progress-report.md."""
import json
from html import escape

import backlog_common as bc

W, H, PAD_L, PAD_R, PAD_T, PAD_B = 680, 340, 56, 20, 36, 56
STATUS_VI = {"Done": "Xong", "In Progress": "Đang làm", "Todo": "Chưa bắt đầu"}


def _status(t):
    if t.get("scope") == "partial":
        return "Làm dở có chủ đích · " + ("viết ca kiểm" if t["role"] == "QA" else "bắt đầu cuối sprint")
    return f"{STATUS_VI[t['status']]} · bị chặn" if t["blocked"] else STATUS_VI[t["status"]]


def by_status_rows(log):
    """Status table required by the brief: Status · issues · SWP · note, for the sprint and the rest of the backlog."""
    swp = {t["id"]: t["swp"] for t in json.loads((bc.ROOT / "swp-report" / "scores.json").read_text(encoding="utf-8"))["tasks"]}
    tasks = log["tasks"]
    commit = [t for t in tasks if t.get("scope", "commit") == "commit"]
    partial = [t for t in tasks if t.get("scope") == "partial"]
    done = [t for t in commit if t["status"] == "Done"]
    carry = [t for t in commit if t["status"] != "Done"]
    todo_in = [t for t in carry if t["worked"] == 0]
    outside = [tid for tid in swp if tid not in {t["id"] for t in tasks}]
    total = lambda ids: sum(swp[i] for i in ids)  # noqa: E731
    ids = lambda ts: [t["id"] for t in ts]  # noqa: E731
    doing = [t for t in carry if t["worked"] > 0] + partial
    rows = ["| Trạng thái (field Status) | Số issue | Tổng SWP | Ghi chú |", "| --- | --- | --- | --- |",
            f"| Done (xong) | {len(done)} | {total(ids(done))} | {len(done)} / {len(commit)} task cam kết; issue đã đóng |",
            f"| In Progress (đang làm) | {len(doing)} | {total(ids(doing))} | "
            + (f"{', '.join(ids([t for t in carry if t['worked'] > 0]))}: cam kết chưa xong, chuyển sang Sprint 2 · " if carry else "")
            + f"{len(partial)} task làm dở có chủ đích (QA viết ca kiểm trước, FE bắt đầu cuối sprint) |",
            f"| In Review | 0 | 0 | Giả lập không tách bước review; task xong là đã review chéo và merge |",
            f"| Todo trong Sprint 1 | {len(todo_in)} | {total(ids(todo_in))} | {'Không có' if not todo_in else ', '.join(ids(todo_in))} |",
            f"| Todo, chưa vào sprint nào | {len(outside)} | {total(outside)} | Chờ Sprint 2 trở đi |",
            f"| **Tổng backlog** | **{len(swp)}** | **{sum(swp.values())}** | Issue nhóm / story / epic không đếm ở đây; Status của chúng tính từ task con |"]
    return rows


def burndown_svg(log):
    days, actual = log["days"], log["burndown"]
    n, top = len(days), max(max(actual), log["committed_hours"]) * 1.1
    x = lambda i: PAD_L + i * (W - PAD_L - PAD_R) / n  # noqa: E731
    y = lambda v: PAD_T + (1 - v / top) * (H - PAD_T - PAD_B)  # noqa: E731
    grid = "".join(f'<line x1="{PAD_L}" y1="{y(v):.1f}" x2="{W - PAD_R}" y2="{y(v):.1f}" stroke="#e3e3e3"/>'
                   f'<text x="{PAD_L - 6}" y="{y(v) + 4:.1f}" text-anchor="end">{v:.0f}</text>'
                   for v in [top / 1.1 * k / 4 for k in range(5)])
    labels = "".join(f'<text x="{x(i):.1f}" y="{H - PAD_B + 18}" text-anchor="middle">{"Đầu" if i == 0 else days[i - 1][5:]}</text>'
                     for i in range(n + 1))
    ideal = f'<line x1="{x(0)}" y1="{y(log["committed_hours"]):.1f}" x2="{x(n):.1f}" y2="{y(0):.1f}" stroke="#8a8a8a" stroke-width="2" stroke-dasharray="6 5"/>'
    pts = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(actual))
    dots = "".join(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="3.5" fill="#1f6feb"/>' for i, v in enumerate(actual))
    legend = (f'<line x1="{W - 250}" y1="18" x2="{W - 222}" y2="18" stroke="#8a8a8a" stroke-width="2" stroke-dasharray="6 5"/>'
              f'<text x="{W - 216}" y="22">Kế hoạch</text>'
              f'<line x1="{W - 140}" y1="18" x2="{W - 112}" y2="18" stroke="#1f6feb" stroke-width="2.5"/>'
              f'<text x="{W - 106}" y="22">Thực tế</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="Segoe UI, Arial, sans-serif" font-size="12" fill="#333">'
            f'<rect width="{W}" height="{H}" fill="#fff"/>'
            f'<text x="{PAD_L}" y="22" font-size="14" font-weight="600">{escape(log["sprint"])} — giờ còn lại</text>'
            f'{grid}{labels}{ideal}<polyline points="{pts}" fill="none" stroke="#1f6feb" stroke-width="2.5"/>{dots}{legend}'
            f'<text x="{(W + PAD_L) / 2}" y="{H - 12}" text-anchor="middle">Cuối ngày (tháng-ngày, {log["start"][:4]})</text></svg>\n')


def report_blocks(log, svg_rel, repo):
    everything, total = log["tasks"], log["committed_hours"]
    tasks = [t for t in everything if t.get("scope", "commit") == "commit"]
    partial = [t for t in everything if t.get("scope") == "partial"]
    done = [t for t in tasks if t["status"] == "Done"]
    done_h = sum(t["est"] for t in done)
    summary = "\n".join([
        "| Chỉ số | Giá trị |", "| --- | --- |",
        f"| Thời gian | {log['start']} → {log['end']} ({len(log['days'])} ngày làm việc) |",
        f"| Sức chứa đội | {log['capacity_hours']:.0f} giờ |",
        f"| Cam kết lúc planning | {len(tasks)} task · {total} giờ ước lượng |",
        f"| Xong | {len(done)} / {len(tasks)} task · {done_h} / {total} giờ ({done_h / total * 100:.0f} %) |",
        f"| Còn lại cuối sprint | {log['burndown'][-1]:.0f} giờ · {len(tasks) - len(done)} task chuyển sang sprint sau |",
        f"| Làm dở có chủ đích (ngoài cam kết) | {len(partial)} task · {sum(t['worked'] for t in partial):g} giờ: QA viết ca kiểm "
        f"{sum(1 for t in partial if t['role'] == 'QA')} story, FE bắt đầu {sum(1 for t in partial if t['role'] != 'QA')} task cuối sprint |",
        f"| Giờ đã làm / sức chứa | {sum(t['worked'] for t in everything):g} / {log['capacity_hours']:.0f} giờ |",
        f"| Task lệch kế hoạch | {sum(1 for t in tasks if t['deviation'])} |"])
    order = {"In Progress": 0, "Todo": 1, "Done": 2}
    status = ["| Task | Story | Phụ trách | Giờ ước | Giờ đã làm | Trạng thái | Xong (kế hoạch → thực tế) |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for t in sorted(tasks, key=lambda t: order[t["status"]]) + partial:
        link = f"[{t['id']}](https://github.com/{repo}/issues/{t['issue']})"
        status.append(f"| {link} {escape(t['title'])} | {t['story']} | {t['person']} | {t['est']} | {t['worked']:g} | "
                      f"{_status(t)} | {t['planned_done_day'][5:] if t['planned_done_day'] else 'sprint sau'} → "
                      f"{t['done_day'][5:] if t['done_day'] else '—'} |")
    ideal = [total * (1 - i / len(log["days"])) for i in range(len(log["days"]) + 1)]
    burn = [f"![Burndown {log['sprint']}]({svg_rel})", "", "| Cuối ngày | Kế hoạch (giờ còn lại) | Thực tế (giờ còn lại) | Lệch |",
            "| --- | --- | --- | --- |"]
    burn += [f"| {'Đầu sprint' if i == 0 else log['days'][i - 1]} | {p:.0f} | {a:.0f} | {a - p:+.0f} |"
             for i, (p, a) in enumerate(zip(ideal, log["burndown"]))]
    devs = ["| Task | Chuyện gì xảy ra | Giờ ước → thực tế | Trạng thái cuối sprint |", "| --- | --- | --- | --- |"]
    devs += [f"| {t['id']} {escape(t['title'])} | {escape(t['deviation'])} | {t['est']} → {t['actual_total']} "
             f"(đã làm {t['worked']:g}) | {_status(t)} |" for t in tasks if t["deviation"]]
    return {"sprint-by-status": "\n".join(by_status_rows(log)), "sprint-summary": summary, "sprint-status": "\n".join(status),
            "sprint-burndown": "\n".join(burn), "sprint-deviations": "\n".join(devs)}


def write_all(log, cfg, out_dir, report_path):
    slug = cfg["sprint"].lower().replace(" ", "-")
    svg_path = out_dir / f"burndown-{slug}.svg"
    svg_path.write_text(burndown_svg(log), encoding="utf-8")
    if report_path.exists():
        repo = bc.load_backlog()[0]["github"]["repo"]
        svg_rel = svg_path.relative_to(report_path.parent).as_posix()
        bc.fill_gen_blocks(report_path, report_blocks(log, svg_rel, repo))
