import csv
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audit"
AUDIT.mkdir(exist_ok=True)
start = time.perf_counter()

try:
    sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()
except Exception:
    sha = "local-uncommitted"

deployer = os.environ.get("GITHUB_ACTOR") or os.environ.get("USERNAME") or os.environ.get("USER") or "local-user"
timestamp = datetime.now(timezone.utc).isoformat()
duration = round(time.perf_counter() - start, 4)

path = AUDIT / "deployment-audit.csv"
new_file = not path.exists()

with path.open("a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    if new_file:
        writer.writerow(["commit_sha", "deployer", "timestamp_utc", "build_duration_seconds", "deployment_status"])
    writer.writerow([sha, deployer, timestamp, duration, "SIMULATED"])

print(f"Audit record written: {path}")
print(f"Commit: {sha}")
print(f"Deployer: {deployer}")
print(f"UTC timestamp: {timestamp}")
print(f"Duration: {duration} seconds")
