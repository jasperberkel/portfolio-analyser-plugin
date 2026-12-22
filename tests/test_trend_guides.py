"""The two native entry points must work from an installed package without app setup."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1] / "plugins/portfolio-analyser"


def references(page):
    return {(page.parent / link.split("#")[0]).resolve()
            for link in re.findall(r"\]\(([^ )]+)\)", page.read_text())
            if not link.startswith(("https://", "#"))}


class TrendGuides(unittest.TestCase):
    def test_portable_entry_points_and_shared_guide(self):
        guide = ROOT / "references/research/trend-research.md"
        publication = ROOT / "skills/run-analysis/SKILL.md"
        for skill in ("market-radar", "instrument-finder"):
            entry = ROOT / "skills" / skill / "SKILL.md"
            with self.subTest(skill=skill):
                self.assertIn(entry, references(publication))
                self.assertIn(guide, references(entry))
                self.assertNotIn("dependencies:", (entry.parent / "agents/openai.yaml").read_text())
                for target in references(entry) | references(guide):
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), target)

    def test_finder_can_finish_with_the_research_and_valuation_specialists(self):
        finder = references(ROOT / "skills/instrument-finder/SKILL.md")
        for skill in ("instrument-research", "instrument-evaluation"):
            self.assertIn(ROOT / "skills" / skill / "SKILL.md", finder)

    def test_managed_research_is_optional_and_reachable_from_interactive_skills(self):
        import json
        guide = ROOT / "references/managed-research.md"
        for skill in ("managed-research", "instrument-finder", "instrument-research",
                      "instrument-evaluation", "market-radar", "earnings-analysis",
                      "portfolio-strategy", "run-analysis", "portfolio-advice"):
            with self.subTest(skill=skill):
                self.assertIn(guide, references(ROOT / "skills" / skill / "SKILL.md"))
        for skill in ("portfolio-import", "instrument-monitor", "earnings-monitor"):
            self.assertNotIn(guide, references(ROOT / "skills" / skill / "SKILL.md"))
        self.assertNotIn("dependencies:", (ROOT / "skills/managed-research/agents/openai.yaml").read_text())
        brief = json.loads(guide.read_text().split("```json")[1].split("```")[0])
        self.assertEqual(set(brief), {"task", "subjects", "horizon_months", "assets", "perspective"})
        self.assertEqual(brief["task"], "compare")
        self.assertGreaterEqual(len(brief["subjects"]), 2)

    def test_chat_guidance_is_available_without_loading_a_personal_skill(self):
        guide = ROOT / "references/investment-chat.md"
        for skill in ("instrument-finder", "market-radar", "portfolio-advice",
                      "portfolio-import", "portfolio-strategy", "run-analysis"):
            with self.subTest(skill=skill):
                self.assertIn(guide, references(ROOT / "skills" / skill / "SKILL.md"))
        self.assertTrue(guide.is_file())
        self.assertFalse(any("skills" in path.relative_to(ROOT).parts for path in references(guide)))

    def test_first_message_examples_are_short_and_cover_outlook_and_loss_risk(self):
        guide = (ROOT / "references/investment-chat.md").read_text()
        examples = re.findall(r"^> (.+)$", guide, re.MULTILINE)
        self.assertGreaterEqual(len(examples), 3)
        for reply in examples:
            with self.subTest(reply=reply):
                self.assertLessEqual(len(reply.split()), 65)
                self.assertRegex(reply, r"(?i)jahr|monat")
                self.assertRegex(reply, r"(?i)risiko|verlust")
                self.assertNotRegex(reply, r"[|=]|\b(?:DCF|EBITDA|KGV)\b")
