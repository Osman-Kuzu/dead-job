import json, sys
from datetime import datetime, timezone
from pathlib import Path

def main():
    if len(sys.argv) != 3:
        print("usage: python dead-job.py <queue.json> <minutes>", file=sys.stderr)
        return 2
    limit = float(sys.argv[2])
    now = datetime.now(timezone.utc)
    jobs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    hits = []
    for job in jobs:
        raw = job["updated"].replace("Z", "+00:00")
        updated = datetime.fromisoformat(raw)
        if updated.tzinfo is None:
            updated = updated.replace(tzinfo=timezone.utc)
        age = (now - updated).total_seconds() / 60
        if age > limit:
            err = job.get("error") or ""
            hits.append(f"{job['id']} age={age:.0f} error={err}")
    if not hits:
        print("dead-job: none")
        return 0
    print("\n".join(hits))
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
