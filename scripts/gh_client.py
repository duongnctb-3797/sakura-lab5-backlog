"""Thin `gh` CLI runner shared by the push scripts: JSON in / out, retry with backoff on transient failures."""
import json
import subprocess
import time


def run(*args, payload=None):
    """Run gh; return parsed JSON stdout (or None for empty / non-JSON output). Raises after 4 failed attempts."""
    for attempt in range(4):  # retry transient failures (secondary rate limit, 5xx) with backoff
        res = subprocess.run(["gh", *args], input=json.dumps(payload) if payload else None,
                             capture_output=True, text=True, encoding="utf-8")
        if res.returncode == 0:
            out = res.stdout.strip()
            if not out:
                return None
            try:
                return json.loads(out)
            except json.JSONDecodeError:
                return out
        print(f"  ! lần {attempt + 1}: {' '.join(args[:3])}: {res.stderr.strip()[:200]}", flush=True)
        time.sleep(5 * 3 ** attempt)
    raise RuntimeError(f"gh thất bại sau 4 lần: {' '.join(args)}")
