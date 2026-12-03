from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class InfrastructureTests(unittest.TestCase):
    def test_template_exists(self):
        self.assertTrue((ROOT / "cloudformation" / "ecs-codedeploy.yml").is_file())

    def test_required_resources_exist(self):
        content = (ROOT / "cloudformation" / "ecs-codedeploy.yml").read_text(encoding="utf-8")
        for resource in (
            "AWS::ECS::Cluster",
            "AWS::ECS::TaskDefinition",
            "AWS::ECS::Service",
            "AWS::CodeDeploy::Application",
            "AWS::CodeDeploy::DeploymentGroup",
            "AWS::ElasticLoadBalancingV2::LoadBalancer",
        ):
            self.assertIn(resource, content)

    def test_blue_green_configuration(self):
        content = (ROOT / "cloudformation" / "ecs-codedeploy.yml").read_text(encoding="utf-8")
        self.assertIn("BLUE_GREEN", content)
        self.assertIn("BlueTargetGroup", content)
        self.assertIn("GreenTargetGroup", content)

if __name__ == "__main__":
    unittest.main()
