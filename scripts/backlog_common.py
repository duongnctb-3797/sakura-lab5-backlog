"""Shared helpers: load backlog JSON and parse the LAB-4 spec (spec/) for coverage checks.

Single source of truth for the backlog is backlog/*.json (see backlog/meta.json).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKLOG_DIR = ROOT / "backlog"
SPEC_SCREENS = ROOT / "spec" / "screens"
ROLE_ORDER = ["BE", "FE", "QA", "Infra"]


def load_backlog():
    """Return (meta, epics) where epics is the list of epic dicts in meta order."""
    meta = json.loads((BACKLOG_DIR / "meta.json").read_text(encoding="utf-8"))
    epics = [json.loads((BACKLOG_DIR / f).read_text(encoding="utf-8")) for f in meta["epic_files"]]
    return meta, epics


def save_backlog(meta, epics):
    """Write epics back (used to persist issue numbers after each GitHub call)."""
    for name, epic in zip(meta["epic_files"], epics):
        (BACKLOG_DIR / name).write_text(json.dumps(epic, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def iter_stories(epics):
    for epic in epics:
        for story in epic["stories"]:
            yield epic, story


def iter_tasks(epics):
    """Yield (epic, story, role, task) for every leaf task."""
    for epic, story in iter_stories(epics):
        for group in story["groups"]:
            for task in group["tasks"]:
                yield epic, story, group["role"], task


def story_task_prefix(story_id):
    """E-TRD-01 -> T-TRD-01- ; P3.1 -> T-P3.1-"""
    return "T-" + (story_id[2:] if story_id.startswith("E-") else story_id) + "-"


def _screen_code(dir_name):
    return dir_name[:9]  # "SC-TRD-02-negotiated-trade" -> "SC-TRD-02"


def _section(text, start_pattern):
    """Text from the heading matching start_pattern to the next heading of the same level."""
    match = re.search(start_pattern, text, re.M)
    if not match:
        return ""
    level = len(text[match.start():].split(" ", 1)[0])
    rest = text[match.end():]
    end = re.search(rf"^#{{1,{level}}} ", rest, re.M)  # next heading of same or higher level
    return rest[: end.start()] if end else rest


def parse_lab5_rows():
    """All 'Việc LAB-5' rows: detail-design §4 rows (P1, A1, L1…) keyed 'SC-XXX-NN P1'."""
    rows = {}
    for design in sorted(SPEC_SCREENS.glob("SC-*/detail-design.md")):
        code = _screen_code(design.parent.name)
        body = _section(design.read_text(encoding="utf-8"), r"^## 4\. .*$")
        for row_id, design_text in re.findall(r"^\| ([A-Z]\d+) \| ([^|]*)\|", body, re.M):
            rows[f"{code} {row_id}"] = design_text.strip()
    return rows


def parse_common_gaps():
    """_common §6.6 rows E1…E5 keyed '_common E1'."""
    text = (SPEC_SCREENS / "_common.md").read_text(encoding="utf-8")
    body = _section(text, r"^### 6\.6 .*$")
    return {f"_common {rid}": t.strip() for rid, t in re.findall(r"^\| (E\d+) \| ([^|]*)\|", body, re.M)}


def parse_screen_items():
    """{screen code: [item No, …]} from screen-spec §3 tables (e.g. '12a')."""
    items = {}
    for spec in sorted(SPEC_SCREENS.glob("SC-*/screen-spec.md")):
        body = _section(spec.read_text(encoding="utf-8"), r"^## 3\. .*$")
        items[_screen_code(spec.parent.name)] = re.findall(r"^\| (\d+[a-z]?) \|", body, re.M)
    return items


def item_base(item_no):
    return int(re.match(r"\d+", item_no).group())


def expand_item_spec(spec):
    """'1-3,6,40' -> set of int bases; a base covers its letter variants (40a, 40b)."""
    bases = set()
    for token in spec.split(","):
        token = token.strip()
        if "-" in token:
            lo, hi = (int(x) for x in token.split("-"))
            bases.update(range(lo, hi + 1))
        elif token:
            bases.add(int(token))
    return bases


def compress_numbers(nums):
    """[1,2,3,6,8,9] -> '1–3, 6, 8–9' (letter variants are folded into their base)."""
    out, nums = [], sorted(set(nums))
    i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else f"{nums[i]}–{nums[j]}")
        i = j + 1
    return ", ".join(out)


def fill_gen_blocks(path, blocks):
    """Replace each <!-- gen:NAME --> … <!-- /gen:NAME --> block of a markdown file; hand-written text is kept.

    Raises SystemExit when a marker is missing so a file never silently drifts from its source.
    """
    import re  # local: only this helper needs it

    text = path.read_text(encoding="utf-8")
    for name, body in blocks.items():
        pattern = re.compile(rf"(<!-- gen:{name} -->\n).*?(<!-- /gen:{name} -->)", re.S)
        if not pattern.search(text):
            raise SystemExit(f"{path.name}: thiếu marker gen:{name}")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    path.write_text(text, encoding="utf-8")
