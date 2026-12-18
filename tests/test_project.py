import json
import unittest
from pathlib import Path

import Program


ROOT = Path(__file__).resolve().parents[1]


class ProjectQualityTests(unittest.TestCase):
    def test_skill_md_exists_and_is_nonempty(self):
        skill_file = ROOT / "SKILL.md"
        self.assertTrue(skill_file.is_file())
        self.assertGreater(len(skill_file.read_text(encoding="utf-8").strip()), 0)

    def test_program_loads_the_same_skill_text(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8").strip()
        self.assertEqual(Program.get_skill(), skill_text)
        self.assertEqual(Program.SKILL, skill_text)

    def test_rules_yaml_exists_and_has_required_sections(self):
        rules_file = ROOT / "Rules-SKILL.yaml"
        self.assertTrue(rules_file.is_file())
        rules = rules_file.read_text(encoding="utf-8")
        for required in (
            "name:",
            "primary_method:",
            "priority_order:",
            "workflow:",
            "final_standard:",
        ):
            self.assertIn(required, rules)

    def test_project_registers_both_skills(self):
        plugin = json.loads(
            (ROOT / ".claude-plugin" / "plugin.json").read_text(
                encoding="utf-8"
            )
        )
        marketplace = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(
                encoding="utf-8"
            )
        )
        expected_skills = ["./arabic-translation", "./translation-checking"]

        self.assertEqual(plugin["name"], "academic-translation")
        self.assertEqual(plugin["skills"], expected_skills)
        self.assertEqual(plugin["version"], "2.2.0")
        self.assertEqual(marketplace["plugins"][0]["skills"], expected_skills)
        self.assertEqual(marketplace["plugins"][0]["version"], "2.2.0")
        self.assertIn(
            "name: arabic-translation",
            (ROOT / "arabic-translation" / "SKILL.md").read_text(encoding="utf-8"),
        )
        self.assertIn(
            "name: translation-checking",
            (ROOT / "CHECK.md").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            (ROOT / "translation-checking" / "SKILL.md").read_text(
                encoding="utf-8"
            ),
            (ROOT / "CHECK.md").read_text(encoding="utf-8"),
        )


if __name__ == "__main__":
    unittest.main()
