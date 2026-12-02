"""Push backlog/*.json to GitHub: issues (epic → story → role group → task), sub-issue links,
Project items with Status, "Phụ trách giả định", SWP and Giờ ước lượng (from swp-report/scores.json).

Idempotent and resumable: issue number / id / project item id are written back into the JSON
right after each call, so a re-run skips finished work and only patches bodies that changed.
Usage: python -I scripts/push-backlog-to-github.py [--dry-run]
"""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog_common as bc  # noqa: E402
import issue_bodies as ib  # noqa: E402

PEOPLE = {"BE": ["BE-1", "BE-2"], "FE": ["FE-1", "FE-2"], "QA": ["QA-1", "QA-2"], "Infra": ["BE-1"]}
LABELS = {"epic": "5319e7", "story": "1d76db", "nhom": "c5def5", "task": "0e8a16", "be": "fbca04",
          "fe": "f9d0c4", "qa": "bfdadc", "infra": "d4c5f9", ib.STAR_LABEL: "d93f0b", "blocked": "b60205"}
DRY = "--dry-run" in sys.argv


def gh(*args, payload=None):
    """Run gh; return parsed JSON stdout (or None). Raises on non-zero exit."""
    if DRY and args[0] != "project" and "GET" not in args and args[0] != "label":
        print("  [dry]", " ".join(args[:4]))
        return {"number": 0, "id": 0, "html_url": "", "body": ""}
    for attempt in range(4):  # retry transient failures (secondary rate limit, 5xx) with backoff
        res = subprocess.run(["gh", *args], input=json.dumps(payload) if payload else None,
                             capture_output=True, text=True, encoding="utf-8")
        if res.returncode == 0:
            return json.loads(res.stdout) if res.stdout.strip() else None
        print(f"  ! lần {attempt + 1}: {' '.join(args[:3])}: {res.stderr.strip()[:200]}", flush=True)
        time.sleep(5 * 3 ** attempt)
    raise RuntimeError(f"gh thất bại sau 4 lần: {' '.join(args)}")


def sha(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def nodes(epics):
    """Every issue node in creation order: (node dict, key, title, labels, body_fn(numbers), parent dict)."""
    for epic in epics:
        yield epic, epic["id"], ib.epic_title(epic), ["epic"], lambda n, e=epic: ib.epic_body(e, REPO), None
    for epic, story in bc.iter_stories(epics):
        yield (story, story["id"], ib.story_title(story), ["story"] + story["screens"],
               lambda n, e=epic, s=story: ib.story_body(e, s, REPO), epic)
    for _, story in bc.iter_stories(epics):
        for g in story["groups"]:
            yield (g, ib.group_key(story, g["role"]), ib.group_title(story, g["role"]),
                   ["nhom", g["role"].lower()], lambda n, s=story, gg=g: ib.group_body(s, gg, n), story)
    for _, story, role, task in bc.iter_tasks(epics):
        group = next(g for g in story["groups"] if g["role"] == role)
        yield (task, task["id"], ib.task_title(task), ib.task_labels(task, role),
               lambda n, s=story, gg=group, t=task: ib.task_body(s, gg, t, REPO, n), group)


def assign_people(epics):
    """Greedy: each story-role group goes to the person of that role with fewer tasks so far."""
    load = {p: 0 for people in PEOPLE.values() for p in people}
    for _, story in bc.iter_stories(epics):
        for g in story["groups"]:
            g.setdefault("assignee", min(PEOPLE[g["role"]], key=lambda p: load[p]))
            load[g["assignee"]] += len(g["tasks"])
    print("Tải giả định (số task):", load)


def ensure_labels(epics):
    screens = {s for *_, t in bc.iter_tasks(epics) for s in t["screens"]} | {s for _, st in bc.iter_stories(epics) for s in st["screens"]}
    for name, color in {**LABELS, **{s: "ededed" for s in screens}}.items():
        gh("label", "create", name, "--repo", REPO, "--color", color, "--force")


def create_and_patch(meta, epics, numbers):
    for node, key, title, labels, body_fn, _ in nodes(epics):
        body = body_fn(numbers)
        if "issue" not in node:
            res = gh("api", f"repos/{REPO}/issues", "--method", "POST", "--input", "-",
                     payload={"title": title, "body": body, "labels": labels})
            node.update(issue=res["number"], issue_id=res["id"], body_sha=sha(body))
            numbers[key] = res["number"]
            print(f"  + #{res['number']} {title}")
            bc.save_backlog(meta, epics)
            time.sleep(1)  # stay under GitHub's secondary limit for content creation
    for node, key, title, labels, body_fn, _ in nodes(epics):  # second pass: deps now have numbers
        body = body_fn(numbers)
        if node.get("body_sha") != sha(body):
            gh("api", f"repos/{REPO}/issues/{node['issue']}", "--method", "PATCH", "--input", "-",
               payload={"title": title, "body": body, "labels": labels})
            node["body_sha"] = sha(body)
            bc.save_backlog(meta, epics)


def link_sub_issues(epics):
    children = {}
    for node, _, _, _, _, parent in nodes(epics):
        if parent is not None:
            children.setdefault(parent["issue"], []).append(node)
    for parent_no, kids in children.items():
        have = {i["id"] for i in gh("api", f"repos/{REPO}/issues/{parent_no}/sub_issues?per_page=100", "--method", "GET") or []}
        for kid in kids:
            if kid["issue_id"] not in have:
                gh("api", f"repos/{REPO}/issues/{parent_no}/sub_issues", "--method", "POST", "--input", "-",
                   payload={"sub_issue_id": kid["issue_id"]})


# Project number fields filled from swp-report/scores.json: field name -> task attribute.
NUMBER_FIELDS = {"SWP": "swp", "Giờ ước lượng": "hours"}


def totals_by_key(epics, attr):
    """Value per issue key from swp-report/scores.json: task = its own value; group / story / epic = sum."""
    path = bc.ROOT / "swp-report" / "scores.json"
    if not path.exists():
        return {}
    task_val = {t["id"]: t[attr] for t in json.loads(path.read_text(encoding="utf-8"))["tasks"] if attr in t}
    out = {}
    for epic in epics:
        for story in epic["stories"]:
            for g in story["groups"]:
                if not all(t["id"] in task_val for t in g["tasks"]):
                    return {}  # step not done for every task yet: write nothing rather than partial sums
                group_total = sum(task_val[t["id"]] for t in g["tasks"])
                out.update({t["id"]: task_val[t["id"]] for t in g["tasks"]})
                out[ib.group_key(story, g["role"])] = group_total
                out[story["id"]] = out.get(story["id"], 0) + group_total
            out[epic["id"]] = out.get(epic["id"], 0) + out[story["id"]]
    return out


def add_to_project(meta, epics):
    gcfg = meta["github"]
    owner, number = gcfg["project_owner"], str(gcfg["project_number"])
    project_id = gh("project", "view", number, "--owner", owner, "--format", "json")["id"]
    fields = {f["name"]: f for f in gh("project", "field-list", number, "--owner", owner, "--format", "json")["fields"]}
    numbers_by_field = {name: totals_by_key(epics, attr) for name, attr in NUMBER_FIELDS.items()}

    def set_option(item, field, option):
        f = fields[field]
        opt = next(o["id"] for o in f["options"] if o["name"] == option)
        gh("project", "item-edit", "--id", item, "--project-id", project_id, "--field-id", f["id"],
           "--single-select-option-id", opt)

    for node, key, _, _, _, parent in nodes(epics):
        if "item" not in node:
            url = f"https://github.com/{REPO}/issues/{node['issue']}"
            node["item"] = gh("project", "item-add", number, "--owner", owner, "--url", url, "--format", "json")["id"]
            set_option(node["item"], "Status", "Todo")
            bc.save_backlog(meta, epics)
        person = node.get("assignee") or (parent or {}).get("assignee")
        if person and node.get("assignee_set") != person:
            set_option(node["item"], "Phụ trách giả định", person)
            node["assignee_set"] = person
            bc.save_backlog(meta, epics)
        for name, attr in NUMBER_FIELDS.items():
            value = numbers_by_field[name].get(key)
            if value is not None and node.get(f"{attr}_set") != value:  # e.g. swp_set, hours_set
                gh("project", "item-edit", "--id", node["item"], "--project-id", project_id,
                   "--field-id", fields[name]["id"], "--number", str(value))
                node[f"{attr}_set"] = value
                bc.save_backlog(meta, epics)


def main():
    global REPO
    sys.stdout.reconfigure(encoding="utf-8")
    meta, epics = bc.load_backlog()
    REPO = meta["github"]["repo"]
    numbers = {key: node["issue"] for node, key, *_ in nodes(epics) if "issue" in node}
    assign_people(epics)
    if DRY:
        print(f"{sum(1 for _ in nodes(epics))} issue sẽ tạo / cập nhật; {len(numbers)} đã có.")
        return
    bc.save_backlog(meta, epics)
    print("1/4 nhãn"); ensure_labels(epics)
    print("2/4 issue"); create_and_patch(meta, epics, numbers)
    print("3/4 sub-issue"); link_sub_issues(epics)
    print("4/4 Project"); add_to_project(meta, epics)
    print("OK")


if __name__ == "__main__":
    main()
