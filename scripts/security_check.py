import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audit"
AUDIT.mkdir(exist_ok=True)
REPORT = AUDIT / "security-report.json"

parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group(required=True)
group.add_argument("--simulate-vulnerability", action="store_true")
group.add_argument("--remediated", action="store_true")
args = parser.parse_args()

if args.simulate_vulnerability:
    result = {
        "exercise": "Simulated container base-image security incident",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "image": "example/legacy-base:1.0",
        "finding": "SIMULATED-CRITICAL",
        "severity": "CRITICAL",
        "status": "DETECTED",
        "message": "Training-only finding. No real CVE or vulnerable image was scanned.",
        "recommended_action": "Replace the outdated base image with an approved, patched image pinned by digest; rebuild and rescan."
    }
    print("SIMULATED CRITICAL VULNERABILITY DETECTED")
else:
    result = {
        "exercise": "Container base-image remediation",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "image": "python:3.12-slim",
        "status": "REMEDIATION-PASSED",
        "message": "Training remediation step completed. Pin an approved image digest and run a real scanner before production."
    }
    print("SIMULATED REMEDIATION PASSED")

REPORT.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(f"Report saved to {REPORT}")
