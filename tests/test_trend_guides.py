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
