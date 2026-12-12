"""Run with python tests/check_skill.py from a checkout. No network or dependencies."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "references/templates.md"
PATTERNS = ROOT / "references/patterns.md"
TARGETS = ROOT / "references/targets.md"
SKILL = ROOT / "SKILL.md"
ROUTES = {"M": "Claude", "N": "OpenAI", "O": "Codex"}


def prose(path):
    """Exclude fenced examples from the headings, links and table rows under test."""
    text = path.read_text(encoding="utf-8")
    return re.sub(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", "", text, flags=re.M | re.S)


def slug(title):
    # GitHub keeps adjacent spaces around punctuation as separate hyphens.
    return re.sub(r"[^\w -]", "", title.lower().strip()).replace(" ", "-")


class SkillChecks(unittest.TestCase):
    def test_package(self):
        for path in (SKILL, TEMPLATES, PATTERNS, TARGETS, ROOT / "agents/openai.yaml", ROOT / "LICENSE"):
            self.assertGreater(path.stat().st_size, 0, path.name)
        manifest = prose(SKILL).split("---", 2)[1]
        self.assertRegex(manifest, r"(?m)^name: *prompt-master *$")
        for ref in (TEMPLATES, PATTERNS, TARGETS):
            self.assertIn(ref.relative_to(ROOT).as_posix(), prose(SKILL))

    def test_local_links(self):
        for source in [*ROOT.glob("*.md"), *(ROOT / "references").glob("*.md")]:
            for href in re.findall(r"\]\(([^)\s]+)\)", prose(source)):
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(source=source.name, link=href):
                    target = (source.parent / unquote(url.path)).resolve() if url.path else source
                    self.assertIn(ROOT, target.parents)
                    self.assertTrue(target.exists(), target)
                    if url.fragment:
                        titles = re.findall(r"^#{1,6} +(.+)$", prose(target), re.M)
                        self.assertIn(unquote(url.fragment), {slug(t) for t in titles})

    def test_template_index(self):
        text = prose(TEMPLATES)
        titles = re.findall(r"^## (Template [A-Z]\b.*)$", text, re.M)
        letters = [title.split()[1] for title in titles]
        self.assertEqual(letters, list("ABCDEFGHIJKLMNO"))
        entries = re.findall(r"^\| *\[([A-Z])\b[^\]]*\]\(#([^)]+)\)", text, re.M)
        self.assertEqual(entries, list(zip(letters, map(slug, titles))))
        for letter, title in zip(letters, titles):
            if letter in ROUTES:
                self.assertIn(ROUTES[letter], title)

    def test_entrypoint_routes(self):
        # Compare both the destination table and the operational instructions.
        text = prose(SKILL)
        for letter, name in ROUTES.items():
            rows = [line for line in text.splitlines()
                    if line.startswith("|") and "Template " in line
                    and name in line.split("|")[1]]
            with self.subTest(destination=name):
                self.assertEqual(len(rows), 1)
                self.assertEqual(re.findall(r"Template ([A-Z])\b", rows[0]), [letter])
                rules = [line for line in text.splitlines()
                         if line.startswith("- **") and name in line.split("**")[1]]
                self.assertEqual(len(rules), 1)
                self.assertEqual(re.findall(r"Template ([A-Z])\b", rules[0]), [letter])

    def test_patterns(self):
        rows = re.findall(r"^\| *(\d+) *\|(.+)$", prose(PATTERNS), re.M)
        self.assertEqual([int(key) for key, _ in rows], list(range(1, 38)))
        fix = dict(rows)["36"].rstrip(" |").split("|")[-1]
        # Compare the order of target names with the order of template IDs.
        names = re.findall(r"\b(?:Claude|OpenAI|ChatGPT|Codex)\b", fix)
        targets = [name.replace("ChatGPT", "OpenAI") for name in names]
        letters = re.findall(r"\b[MNO]\b", fix)
        self.assertCountEqual(letters, ROUTES.keys())
        self.assertEqual(list(dict.fromkeys(targets)), [ROUTES[key] for key in letters])


if __name__ == "__main__":
    unittest.main()
