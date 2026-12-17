import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def strip_frontmatter(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        closing = text.find("\n---\n", 4)
        if closing != -1:
            text = text[closing + 5:]
    return text.strip()


class SkillSourceTests(unittest.TestCase):
    def test_independent_skill_sources_are_synchronized(self):
        self.assertEqual(
            strip_frontmatter(ROOT / "arabic-translation" / "SKILL.md"),
            (ROOT / "SKILL.md").read_text(encoding="utf-8").strip(),
        )
        self.assertEqual(
            strip_frontmatter(ROOT / "translation-checking" / "SKILL.md"),
            strip_frontmatter(ROOT / "CHECK.md"),
        )

    def test_translation_instruction_covers_verified_grammar_domains(self):
        text = "\n".join(
            (ROOT / name).read_text(encoding="utf-8")
            for name in (
                "SKILL.md",
                "CHECK.md",
                "Rules-SKILL.yaml",
                "Rules-CHECK.yaml",
            )
        )
        required_terms = (
            "Nahwu",
            "Sharaf",
            "dhamir",
            "jumlah ismiyyah",
            "jumlah fi'liyyah",
            "idhafah",
            "na'at",
            "man'ut",
            "jar-majrur",
            "nafy",
            "istitsna'",
            "istilah syar'i",
            "teks tidak terbaca",
        )
        for term in required_terms:
            self.assertIn(term.lower(), text.lower())


if __name__ == "__main__":
    unittest.main()
