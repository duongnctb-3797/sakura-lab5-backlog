"""Push a simulated sprint (progress/sprint-N-log.json) to GitHub: Iteration + Status on Project items, close Done issues.

Tasks in the log get the sprint's Iteration and their end-of-sprint Status. Parent issues (role group, story,
epic) get a Status rolled up from all their tasks: Done when every task is Done, In Progress when any task
was worked on; untouched otherwise. Issues whose node is Done are closed (reason: completed).
Reads the current Project / issue state once and only changes what differs, so re-running is safe.
Usage (repo root): python -I -u scripts/push-sprint-to-github.py [progress/sprint-1-log.json] [--dry-run]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog_common as bc  # noqa: E402
import gh_client  # noqa: E402

DRY = "--dry-run" in sys.argv
ITERATION_QUERY = """query($o:String!,$n:Int!){user(login:$o){projectV2(number:$n){id fields(first:50){nodes{
... on ProjectV2IterationField{id name configuration{iterations{id title}}}
... on ProjectV2SingleSelectField{id name options{id name}}}}}}}"""


def rollup(epics, task_status):
    """Status per issue node: tasks from the log (others Todo); parents Done / In Progress / None."""
    out = {}
    for epic in epics:
        epic_tasks = []
        for story in epic["stories"]:
            story_tasks = []
            for g in story["groups"]:
                states = [task_status.get(t["id"], "Todo") for t in g["tasks"]]
                for t in g["tasks"]:
                    out[t["issue"]] = (t, task_status.get(t["id"]))
                out[g["issue"]] = (g, _parent(states))
                story_tasks += states
            out[story["issue"]] = (story, _parent(story_tasks))
            epic_tasks += story_tasks
        out[epic["issue"]] = (epic, _parent(epic_tasks))
    return out


def _parent(states):
    if all(s == "Done" for s in states):
        return "Done"
    return "In Progress" if any(s != "Todo" for s in states) else None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    log = json.loads((bc.ROOT / (args[0] if args else "progress/sprint-1-log.json")).read_text(encoding="utf-8"))
    meta, epics = bc.load_backlog()
    owner, number, repo = meta["github"]["project_owner"], meta["github"]["project_number"], meta["github"]["repo"]

    project = gh_client.run("api", "graphql", "-f", f"query={ITERATION_QUERY}", "-f", f"o={owner}",
                            "-F", f"n={number}")["data"]["user"]["projectV2"]
    fields = {f["name"]: f for f in project["fields"]["nodes"] if f}
    status_opt = {o["name"]: o["id"] for o in fields["Status"]["options"]}
    iteration = next(i for i in fields["Iteration"]["configuration"]["iterations"] if i["title"] == log["sprint"])
    items = {i["content"]["number"]: i for i in
             gh_client.run("project", "item-list", str(number), "--owner", owner, "--limit", "500", "--format", "json")["items"]}
    open_issues = {i["number"] for i in gh_client.run("issue", "list", "--repo", repo, "--state", "open",
                                                      "--limit", "500", "--json", "number")}

    def edit(item_id, *flags):
        if DRY:
            print("  [dry] item-edit", item_id[-6:], *flags)
            return
        gh_client.run("project", "item-edit", "--id", item_id, "--project-id", project["id"], *flags)

    task_status = {t["id"]: t["status"] for t in log["tasks"]}
    sprint_tasks = set(task_status)
    changes = 0
    for issue_no, (node, status) in rollup(epics, task_status).items():
        item = items[issue_no]
        if node.get("id") in sprint_tasks and (item.get("iteration") or {}).get("title") != log["sprint"]:
            edit(item["id"], "--field-id", fields["Iteration"]["id"], "--iteration-id", iteration["id"])
            changes += 1
        if status and item.get("status") != status:
            edit(item["id"], "--field-id", fields["Status"]["id"], "--single-select-option-id", status_opt[status])
            changes += 1
        if status == "Done" and issue_no in open_issues:
            if DRY:
                print("  [dry] close", issue_no)
            else:
                gh_client.run("issue", "close", str(issue_no), "--repo", repo, "--reason", "completed")
            changes += 1
    print(f"OK: {log['sprint']} · {len(sprint_tasks)} task trong sprint · {changes} thay đổi{' (dry-run)' if DRY else ''}")


if __name__ == "__main__":
    main()
