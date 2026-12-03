from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

FILES = [
    "app/app.py",
    "tests/test_app.py",
    "Dockerfile",
    "requirements.txt",
    ".github/workflows/pipeline.yml",
    "cloudformation/ecs-codedeploy.yml",
    "scripts/rolling_deploy.py",
    "scripts/audit_logger.py",
    "scripts/security_check.py",
    "docs/TROUBLESHOOTING.md",
    "README.md",
]

class ProjectTests(unittest.TestCase):
    def test_required_files(self):
        for name in FILES:
            with self.subTest(file=name):
                self.assertTrue((ROOT / name).is_file(), f"Missing {name}")

    def test_workflow_stages(self):
        content = (ROOT / ".github/workflows/pipeline.yml").read_text(encoding="utf-8")
        for stage in ("stage1-quality", "stage2-container", "stage3-infrastructure", "stage4-deployment"):
            self.assertIn(stage, content)

    def test_dockerfile(self):
        content = (ROOT / "Dockerfile").read_text(encoding="utf-8")
        self.assertIn("EXPOSE 8000", content)

if __name__ == "__main__":
    unittest.main()
