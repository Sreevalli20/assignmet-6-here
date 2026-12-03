import unittest
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable

class PipelineTests(unittest.TestCase):
    def test_successful_deployment(self):
        result = subprocess.run(
            [PYTHON, str(ROOT / "scripts/rolling_deploy.py")],
            cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("SUCCESS", (ROOT / "audit/deployment-result.json").read_text(encoding="utf-8"))

    def test_failed_deployment_rolls_back(self):
        result = subprocess.run(
            [PYTHON, str(ROOT / "scripts/rolling_deploy.py"), "--fail-at", "50"],
            cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("ROLLED_BACK", (ROOT / "audit/deployment-result.json").read_text(encoding="utf-8"))

    def test_vulnerability_simulation(self):
        result = subprocess.run(
            [PYTHON, str(ROOT / "scripts/security_check.py"), "--simulate-vulnerability"],
            cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("CRITICAL", (ROOT / "audit/security-report.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
