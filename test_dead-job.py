import json, subprocess, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

class T(unittest.TestCase):
    def test_old(self):
        now = datetime.now(timezone.utc)
        old = (now - timedelta(hours=2)).strftime("%Y-%m-%dT%H:%M:%SZ")
        fresh = (now - timedelta(minutes=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        jobs = [{"id":"a","updated":old,"error":"boom"},{"id":"b","updated":fresh,"error":""}]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "queue.json"
            p.write_text(json.dumps(jobs), encoding="utf-8")
            r = subprocess.run([sys.executable, "dead-job.py", str(p), "30"], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("a age=", r.stdout)
        self.assertIn("error=boom", r.stdout)
        self.assertNotIn("b age=", r.stdout)

if __name__ == "__main__":
    unittest.main()
