"""Render Markdown from backlog/*.json (single source of truth).

Writes:
  project/01_management/stories/story-{ID}.md   one file per story
  project/01_management/task-list.md             index of every task (+ Issue URL once pushed)
  task-breakdown.md                              only the blocks between <!-- gen:NAME --> markers
Usage: python -I scripts/render-backlog.py   (runs the coverage check first; stops if it fails)
"""
import importlib.util
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog_common as bc  # noqa: E402
import spec_issue_table  # noqa: E402

_spec = importlib.util.spec_from_file_location("coverage_check", Path(__file__).with_name("check-backlog-coverage.py"))
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

MGMT = bc.ROOT / "project" / "01_management"
STAR = "★"


def story_file(story):
    return f"story-{story['id']}.md"


def render_story(epic, story):
    lines = [f"# {story['id']} · {story['title']}", "",
             "> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.", "",
             "| Mục | Giá trị |", "| --- | --- |",
             f"| Epic | {epic['id']} {epic['title']} |",
             f"| Function | {story['function']} |",
             f"| Feature | {', '.join(story['features']) or '—'} |",
             f"| Task LAB-1 tương ứng | {', '.join(story['lab1'])} |",
             f"| Màn hình | {', '.join(story['screens']) or '— (không có màn riêng)'} |",
             f"| Role | {story['roles']} |", "",
             f"**User story:** {story['user_story']}", "",
             f"**Phạm vi:** {story['scope']}", "",
             f"**Ngoài phạm vi:** {story['out_of_scope']}", "",
             "## Tiêu chí chấp nhận (AC)", ""]
    lines += [f"- {ac}" for ac in story["ac"]]
    if story.get("ac_out"):
        lines += ["", f"*AC không nằm trong backlog này:* {story['ac_out']}"]
    lines += ["", f"**Ràng buộc kỹ thuật:** {story['constraints']}", "",
              f"**Điểm chờ KH:** {story['pending']}", "", "## Task", "",
              "| Nhóm | Mã | Task | Màn hình | Phụ thuộc |", "| --- | --- | --- | --- | --- |"]
    for group in story["groups"]:
        for task in group["tasks"]:
            star = f"{STAR} " if task.get("star") else ""
            lines.append(f"| {group['role']} | {task['id']} | {star}{task['title']} | "
                         f"{', '.join(task['screens']) or '—'} | {', '.join(task.get('dep', [])) or '—'} |")
    return "\n".join(lines) + "\n"


def _existing_task_rows(path):
    """{task id: cells} from a previous task-list.md, so tracked columns survive a re-render."""
    if not path.exists():
        return {}
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| T-"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            rows[cells[0]] = cells
    return rows


def render_task_list(epics, previous, repo):
    """Columns from JSON are regenerated; Issue, Phụ trách, Trạng thái, dates, Ghi chú are kept from `previous`."""
    rows = []
    for _, story, role, task in bc.iter_tasks(epics):
        star = f"{STAR} " if task.get("star") else ""
        old = previous.get(task["id"]) or [task["id"], "", "", "", "", "", "Chưa bắt đầu", "", "", str(date.today()), ""]
        issue = f"[#{task['issue']}](https://github.com/{repo}/issues/{task['issue']})" if task.get("issue") else old[1]
        group = next(g for g in story["groups"] if g["role"] == role)
        assignee = group.get("assignee") or old[5]
        rows.append(f"| {task['id']} | {issue} | {star}{task['title']} | {story['id']} | {role} | "
                    f"{assignee} | {old[6]} | {old[7]} | {old[8]} | {old[9]} | {old[10]} |")
    head = ["# Task list", "",
            "> Bảng tổng của mọi task; chi tiết (AC, spec) nằm ở issue GitHub và `stories/`. "
            "Sinh từ `backlog/` bằng `scripts/render-backlog.py`.", "",
            "## 1. Task", "",
            "| Mã | Issue GitHub | Task | Story (WBS) | Nhóm | Phụ trách | Trạng thái | Bắt đầu | Kết thúc | Cập nhật | Ghi chú |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    tail = ["", "## 2. Trạng thái", "",
            "| Trạng thái | Nghĩa |", "| --- | --- |",
            "| Chưa bắt đầu | Đã có issue, chưa làm |", "| Đang làm | In Progress |",
            "| Đang review | In Review |", "| Xong | Done, issue đã đóng |", "| Tạm dừng | Blocked, ghi lý do ở Ghi chú |",
            "", "## 3. Quy ước", "",
            "- Mã task `T-{nhóm}-{số story}-{nn}`, đánh liền trong story theo BE → FE → QA → Infra (task-breakdown §1).",
            f"- {STAR} = nhãn `rang-buoc-dac-thu`.",
            "- Task luôn là con của một nhóm BE / FE / QA / Infra của một story; không có task mồ côi."]
    return "\n".join(head + rows + tail) + "\n"




def render_blocks(meta, epics):
    cov, expected, _ = check.coverage(meta, epics)
    tasks = list(bc.iter_tasks(epics))
    blocks = {}

    summary = ["| Epic | Story | Nhóm | Task | ★ |", "| --- | --- | --- | --- | --- |"]
    for epic in epics:
        ts = [t for e, _, _, t in tasks if e is epic]
        summary.append(f"| {epic['id']} {epic['title']} | {len(epic['stories'])} | "
                       f"{sum(len(s['groups']) for s in epic['stories'])} | {len(ts)} | {sum(1 for t in ts if t.get('star'))} |")
    summary.append(f"| **Tổng** | **{sum(len(e['stories']) for e in epics)}** | "
                   f"**{sum(len(s['groups']) for e in epics for s in e['stories'])}** | **{len(tasks)}** | "
                   f"**{sum(1 for *_, t in tasks if t.get('star'))}** |")
    blocks["summary"] = summary

    task_rows = ["| Epic | Story | Nhóm | Mã | Task | Màn hình |", "| --- | --- | --- | --- | --- | --- |"]
    for epic, story, role, task in tasks:
        star = f"{STAR} " if task.get("star") else ""
        task_rows.append(f"| {epic['id']} | [{story['id']}](project/01_management/stories/{story_file(story)}) | {role} | "
                         f"{task['id']} | {star}{task['title']} | {', '.join(task['screens']) or '—'} |")
    blocks["tasks"] = task_rows

    def owners(dim, key):
        return ", ".join(cov[dim].get(key, [])) or "**thiếu**"

    items_by_owner = {}
    for key in expected["items"]:
        screen, item = key.split(" #")
        items_by_owner.setdefault((screen, owners("items", key)), []).append(bc.item_base(item))
    cov_rows = ["**Chiều 1 — item / event / validation của 7 screen spec** (event, validation đi theo item)", "",
                "| Màn | Item | Task |", "| --- | --- | --- |"]
    cov_rows += [f"| {s} | {bc.compress_numbers(n)} | {o} |" for (s, o), n in items_by_owner.items()]
    for title, dim in (("Chiều 2 — feature", "features"), ("Chiều 3 — task LAB-1", "lab1"),
                       ("Chiều 4 — dòng \"Việc LAB-5\" (detail-design §4, _common §6.6)", "lab5"),
                       ("Thêm — data-model D / G", "data_model")):
        cov_rows += ["", f"**{title}**", "", "| Mục | Task / story / NI |", "| --- | --- |"]
        cov_rows += [f"| {k} | {owners(dim, k)} |" for k in expected[dim]]
    blocks["coverage"] = cov_rows

    wbs = ["| Epic | Story | Tên | Function | Màn hình | Nhóm | Task |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for epic, story in bc.iter_stories(epics):
        wbs.append(f"| {epic['id']} {epic['title']} | [{story['id']}](stories/{story_file(story)}) | {story['title']} | "
                   f"{story['function']} | {', '.join(story['screens']) or '—'} | "
                   f"{' / '.join(g['role'] for g in story['groups'])} | {sum(len(g['tasks']) for g in story['groups'])} |")
    blocks["wbs"] = wbs

    ni_rows = ["| Mã | Việc | Vì sao | Mục đối chiếu |", "| --- | --- | --- | --- |"]
    for ni in meta["not_issue"]:
        refs = [r for k in ("lab5", "features", "lab1", "dg") for r in ni.get(k, [])]
        ni_rows.append(f"| {ni['id']} | {ni['what']} | {ni['why']} | {', '.join(refs) or '—'} |")
    blocks["not-issue"] = ni_rows
    blocks["spec-issue"] = spec_issue_table.rows(meta, epics, bc.iter_tasks)
    return blocks


def _marker(name):
    return re.compile(rf"(<!-- gen:{name} -->\n).*?(<!-- /gen:{name} -->)", re.S)


def check_markers(targets):
    """targets: {path: [block names]} — fail before any file is written."""
    missing = [f"{p.name}: gen:{n}" for p, names in targets.items() for n in names
               if not _marker(n).search(p.read_text(encoding="utf-8"))]
    if missing:
        sys.exit("Thiếu marker: " + ", ".join(missing))


def fill_markers(path, blocks):
    text = path.read_text(encoding="utf-8")
    for name, rows in blocks.items():
        text = _marker(name).sub(lambda m: m.group(1) + "\n".join(rows) + "\n" + m.group(2), text)
    path.write_text(text, encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    meta, epics = bc.load_backlog()
    problems = check.check_structure(epics) + check.coverage(meta, epics)[2]
    if problems:
        sys.exit("Kiểm tra không đạt, chạy scripts/check-backlog-coverage.py để xem.")
    blocks = render_blocks(meta, epics)
    wbs = {"wbs": blocks.pop("wbs")}
    check_markers({MGMT / "schedule.md": list(wbs), bc.ROOT / "task-breakdown.md": list(blocks)})
    (MGMT / "stories").mkdir(parents=True, exist_ok=True)
    for epic, story in bc.iter_stories(epics):
        (MGMT / "stories" / story_file(story)).write_text(render_story(epic, story), encoding="utf-8")
    task_list = MGMT / "task-list.md"
    task_list.write_text(render_task_list(epics, _existing_task_rows(task_list), meta["github"]["repo"]), encoding="utf-8")
    fill_markers(MGMT / "schedule.md", wbs)
    fill_markers(bc.ROOT / "task-breakdown.md", blocks)
    print(f"OK: {sum(1 for _ in bc.iter_stories(epics))} story, task-list.md, task-breakdown.md")


if __name__ == "__main__":
    main()
