"""The first-run questions: step 0 for people with no topic, and the plain wording."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Onboarding(unittest.TestCase):
    def test_step_0_comes_before_the_questions(self):
        text = (ROOT / "onboarding" / "questions.md").read_text(encoding="utf-8")
        self.assertLess(text.index("## Step 0: no topic yet"), text.index("## The questions"))
        for choice in ("I have a topic", "Help me find one", "Show me a sample course first"):
            self.assertIn(f". {choice}\n", text)
        skill = (ROOT / "skills" / "course-builder" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Step 0: no topic yet", skill)

    def test_questions_4_and_6_wording(self):
        text = (ROOT / "onboarding" / "questions.md").read_text(encoding="utf-8")
        self.assertIn("### 4. When something is hard to understand, what do you reach for first?", text)
        self.assertIn("### 6. How do you want to check that you remember it?", text)
        self.assertNotIn("clicking", text)
