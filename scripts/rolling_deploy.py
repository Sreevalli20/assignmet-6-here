import argparse
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audit"
AUDIT.mkdir(exist_ok=True)

def deploy(fail_at=None):
    old_version = "v1"
    new_version = "v2"
    traffic = 0
    events = []

    print("Starting rolling deployment simulation")
    print(f"Current version: {old_version}")
    print(f"Candidate version: {new_version}")

    for percentage in (25, 50, 75, 100):
        time.sleep(0.1)
        healthy = fail_at != percentage
        event = {
            "traffic_percent": percentage,
            "version": new_version,
            "health": "healthy" if healthy else "unhealthy"
        }
        events.append(event)
        print(f"Traffic {percentage}% -> {event['health']}")

        if not healthy:
            result = {
                "status": "ROLLED_BACK",
                "active_version": old_version,
                "failed_at_percent": percentage,
                "events": events
            }
            (AUDIT / "deployment-result.json").write_text(
                json.dumps(result, indent=2), encoding="utf-8"
            )
            print("Health check failed. Rolling back to v1.")
            return False

        traffic = percentage

    result = {
        "status": "SUCCESS",
        "active_version": new_version,
        "traffic_percent": traffic,
        "events": events
    }
    (AUDIT / "deployment-result.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("Deployment successful. Version v2 is active.")
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fail-at", type=int, choices=[25, 50, 75, 100])
    args = parser.parse_args()
    raise SystemExit(0 if deploy(args.fail_at) else (1 if args.fail_at is None else 0))
