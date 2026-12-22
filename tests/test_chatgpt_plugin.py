import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "chatgpt-plugin" / "app"))

from config import load_params
from main import app
from package_chatgpt_plugin import create_archive


class ChatGPTPluginTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_skill_endpoint_returns_original_skill(self):
        response = self.client.get("/skill")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Arabic Translation")
        self.assertEqual(
            response.json()["content"],
            (ROOT / "SKILL.md").read_text(encoding="utf-8"),
        )

    def test_rules_endpoint_returns_original_rules(self):
        response = self.client.get("/rules")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["content"],
            (ROOT / "Rules-SKILL.yaml").read_text(encoding="utf-8"),
        )

    def test_translation_checking_rules_endpoint_returns_rules(self):
        response = self.client.get("/translation-checking/rules")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Rules-CHECK.yaml")
        self.assertEqual(
            response.json()["content"],
            (ROOT / "Rules-CHECK.yaml").read_text(encoding="utf-8"),
        )

    def test_translation_checking_endpoint_returns_skill(self):
        response = self.client.get("/translation-checking")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Translation checking")
        self.assertEqual(
            response.json()["content"],
            (ROOT / "CHECK.md").read_text(
                encoding="utf-8"
            ),
        )

    def test_plugin_metadata_requires_public_deployment_configuration(self):
        with patch.dict(os.environ, {}, clear=True):
            response = self.client.get("/.well-known/ai-plugin.json")

        self.assertEqual(response.status_code, 503)

    def test_plugin_manifest_and_openapi_use_configured_public_origin(self):
        environment = {
            "PLUGIN_BASE_URL": "https://translation.example.org",
            "PLUGIN_CONTACT_EMAIL": "maintainer@example.org",
        }
        with patch.dict(os.environ, environment, clear=True):
            manifest_response = self.client.get("/.well-known/ai-plugin.json")
            openapi_response = self.client.get("/openapi.yaml")

        self.assertEqual(manifest_response.status_code, 200)
        manifest = json.loads(manifest_response.content)
        self.assertEqual(
            manifest["api"]["url"],
            "https://translation.example.org/openapi.yaml",
        )
        self.assertEqual(openapi_response.status_code, 200)
        self.assertIn("url: https://translation.example.org", openapi_response.text)
        self.assertIn("/translation-checking:", openapi_response.text)
        self.assertIn("/translation-checking/rules:", openapi_response.text)
        self.assertNotIn("YOUR_PUBLIC_DOMAIN", openapi_response.text)

    def test_archive_contains_original_skill_and_plugin_integration(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            archive_path = create_archive(
                ROOT, Path(temporary_directory) / "academic-translation.zip"
            )
            with ZipFile(archive_path) as archive:
                names = set(archive.namelist())
                self.assertIn("SKILL.md", names)
                self.assertIn("CHECK.md", names)
                self.assertIn("Rules-SKILL.yaml", names)
                self.assertIn("Rules-CHECK.yaml", names)
                self.assertIn("chatgpt-plugin/ai-plugin.json.template", names)
                self.assertIn("chatgpt-plugin/openapi.yaml", names)
                self.assertIn("chatgpt-plugin/app/config.py", names)
                self.assertIn("chatgpt-plugin/app/main.py", names)
                self.assertIn("chatgpt-plugin/config/params.yaml", names)
                self.assertIn("chatgpt-plugin/requirements.lock", names)
                self.assertIn("chatgpt-plugin/requirements-dev.lock", names)
                self.assertFalse(any(name.startswith(".git/") for name in names))
                self.assertEqual(
                    archive.read("SKILL.md"),
                    (ROOT / "SKILL.md").read_bytes(),
                )
                self.assertEqual(
                    archive.read("CHECK.md"),
                    (ROOT / "CHECK.md").read_bytes(),
                )

    def test_runtime_params_yaml_is_valid_and_matches_app(self):
        params = load_params()
        for section in ("service", "encoding", "paths", "documents", "openapi", "env"):
            self.assertIn(section, params)
        self.assertEqual(app.title, params["service"]["title"])
        self.assertEqual(app.version, params["service"]["version"])
        self.assertEqual(
            self.client.get("/healthz").json(),
            {"status": params["service"]["health_status"]},
        )

    def test_load_params_rejects_invalid_yaml_mapping(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            bad_file = Path(temporary_directory) / "params.yaml"
            bad_file.write_text("- not-a-mapping\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_params(bad_file)


if __name__ == "__main__":
    unittest.main()
