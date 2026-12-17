import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class IntegrationTests(unittest.TestCase):
    def test_chatgpt_sources_and_endpoints_are_declared(self):
        main = (ROOT / "chatgpt-plugin" / "app" / "main.py").read_text(
            encoding="utf-8"
        )
        openapi = (ROOT / "chatgpt-plugin" / "openapi.yaml").read_text(
            encoding="utf-8"
        )
        for endpoint in (
            "/healthz",
            "/skill",
            "/rules",
            "/translation-checking",
            "/translation-checking/rules",
        ):
            self.assertIn(endpoint, main if endpoint == "/healthz" else main + openapi)
        integration_text = (main + openapi).lower()
        self.assertIn("does not", integration_text)
        self.assertIn("translate", integration_text)
        self.assertIn("check", integration_text)


if __name__ == "__main__":
    unittest.main()
