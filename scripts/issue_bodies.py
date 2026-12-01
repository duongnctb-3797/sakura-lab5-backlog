"""Titles, labels and Markdown bodies of GitHub issues, built from backlog/*.json.

Four levels: epic → story → role group (BE / FE / QA / Infra) → task.
`numbers` maps backlog IDs (T-…, story id, epic id) to issue numbers once created, so bodies
can link dependencies; unknown numbers fall back to the plain ID.
"""
from backlog_common import SPEC_SCREENS

ROLE_NAMES = {"BE": "Backend", "FE": "Frontend", "QA": "Kiểm thử", "Infra": "Hạ tầng"}
STAR_LABEL = "rang-buoc-dac-thu"


def blob(repo, path):
    return f"https://github.com/{repo}/blob/main/{path}"


def group_key(story, role):
    return f"{story['id']}/{role}"


# ---- titles and labels -------------------------------------------------------------------

def epic_title(epic):
    return f"[Epic] {epic['id']} {epic['title']}"


def story_title(story):
    return f"[Story] {story['id']} {story['title']}"


def group_title(story, role):
    return f"[{role}] {story['id']} · {ROLE_NAMES[role]}"


def task_title(task):
    return f"{task['id']} {task['title']}"


def task_labels(task, role):
    labels = ["task", role.lower()] + sorted(set(task["screens"]))
    return labels + [STAR_LABEL] if task.get("star") else labels


# ---- bodies ----------------------------------------------------------------------------

def _ref(dep, numbers):
    return f"#{numbers[dep]} ({dep})" if dep in numbers else dep


def _lab5_link(repo, ref):
    """'SC-TRD-02 P10' -> link to that screen's detail-design §4; '_common E1' -> _common §6.6."""
    if ref.startswith("_common"):
        return f"[{ref}]({blob(repo, 'spec/screens/_common.md')})"
    code, row = ref.split(" ")
    folder = next(SPEC_SCREENS.glob(f"{code}-*"), None)
    path = f"spec/screens/{folder.name}/detail-design.md" if folder else "spec/screens"
    return f"[{code} §4 {row}]({blob(repo, path)})"


def epic_body(epic, repo):
    return "\n".join([
        f"**Mục tiêu:** {epic['goal']}", "",
        f"Story: {', '.join(s['id'] for s in epic['stories'])} (xem sub-issue).", "",
        f"Cách chia và đối chiếu không sót: [task-breakdown.md]({blob(repo, 'task-breakdown.md')})"])


def story_body(epic, story, repo):
    lines = [f"**User story:** {story['user_story']}", "",
             "| Mục | Giá trị |", "| --- | --- |",
             f"| Epic | {epic['id']} {epic['title']} |",
             f"| Function · Feature | {story['function']} · {', '.join(story['features']) or '—'} |",
             f"| Task LAB-1 tương ứng | {', '.join(story['lab1'])} |",
             f"| Màn hình | {', '.join(story['screens']) or '—'} |",
             f"| Role | {story['roles']} |", "",
             f"**Phạm vi:** {story['scope']}", "",
             f"**Ngoài phạm vi:** {story['out_of_scope']}", "",
             "## Tiêu chí chấp nhận", ""]
    lines += [f"- [ ] {ac}" for ac in story["ac"]]
    if story.get("ac_out"):
        lines += ["", f"*Không nằm trong backlog này:* {story['ac_out']}"]
    story_path = f"project/01_management/stories/story-{story['id']}.md"
    lines += ["", f"**Ràng buộc:** {story['constraints']}", f"**Điểm chờ KH:** {story['pending']}", "",
              f"Chi tiết: [story-{story['id']}.md]({blob(repo, story_path)})"]
    return "\n".join(lines)


def group_body(story, group, numbers):
    tasks = group["tasks"]
    outside = sorted({d for t in tasks for d in t.get("dep", []) if not d.startswith(tasks[0]["id"][:-2])})
    lines = [f"Phần **{ROLE_NAMES[group['role']]}** của story {story['id']} {story['title']}.", "",
             f"Phụ trách giả định: **{group.get('assignee', '—')}**", "",
             "## Task (thứ tự gợi ý)", ""]
    lines += [f"- {_ref(t['id'], numbers)} {t['title']}" for t in tasks]
    lines += ["", "## Phụ thuộc ngoài story", ""]
    lines += [f"- {_ref(d, numbers)}" for d in outside] or ["- Không"]
    return "\n".join(lines)


def task_body(story, group, task, repo, numbers):
    lines = [f"**Story:** {story['id']} {story['title']} · **Nhóm:** {group['role']} · "
             f"**Phụ trách giả định:** {group.get('assignee', '—')}", "",
             "## Tiêu chí chấp nhận", ""]
    lines += [f"- [ ] {ac}" for ac in task["ac"]]
    if task.get("lab5"):
        lines += ["", "## Dòng \"Việc LAB-5\" task này phải xong", "",
                  "Prototype LAB-2 khác thiết kế ở các dòng sau; AC trên đã gồm nội dung của chúng.", ""]
        lines += [f"- {_lab5_link(repo, ref)}" for ref in task["lab5"]]
    if task.get("items"):
        lines += ["", "## Item màn hình", ""]
        lines += [f"- {screen}: item {spec}" for screen, spec in task["items"].items()]
    lines += ["", "## Spec", ""] + [f"- {s}" for s in task["spec"]]
    if task.get("dg"):
        lines.append(f"- data-model: {', '.join(task['dg'])}")
    lines += ["", "## Phụ thuộc", ""]
    lines += [f"- {_ref(d, numbers)}" for d in task.get("dep", [])] or ["- Không"]
    if task.get("star"):
        lines += ["", "★ Ràng buộc nghiệp vụ đặc thù — chấm SWP và review riêng (task-breakdown §1)."]
    return "\n".join(lines)
