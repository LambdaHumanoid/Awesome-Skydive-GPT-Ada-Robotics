import json
import unittest

from scripts.catalog import load, validate
from scripts.generate import badge, outputs


class SpotlightTests(unittest.TestCase):
    def test_systems_are_explicit_and_can_coexist(self):
        sample = dict(kind="video", name="Demo", url="https://example.org/demo",
                      added="2026-12-22", description={"en": "Test"},
                      evidence={"demonstrated": "https://example.org/demo"})
        self.assertNotIn("Skydive", badge(sample))
        for key in ("skydive", "gpt-ada"):
            self.assertIn(f"/{key}.svg", badge(dict(sample, systems=[key])))
        validate(dict(sample, systems=["skydive", "gpt-ada"]))
        for values in ([], ["other"], ["gpt-ada", "gpt-ada"]):
            with self.assertRaises(ValueError):
                validate(dict(sample, systems=values))
        with self.assertRaisesRegex(ValueError, "Spotlight"):
            validate(dict(sample, url="https://openai.com/index/voyager/#robotics"))

    def test_official_cases_are_outside_the_community_board(self):
        records = load()
        views = outputs(records)
        self.assertEqual(len(json.loads(views["data/resources.json"])), len(records))
        for lang, page in (("en", "README.md"), ("zh", "README.zh-CN.md")):
            before, rest = views[page].split("## GPT-Ada ", 1)
            feature, after = rest.split("\n## ", 1)
            self.assertIn("## 🔥", before)
            self.assertIn("More projects" if lang == "en" else "更多项目", after)
            for case in ("tasks", "vase", "piano"):
                self.assertEqual(feature.count(f'src="assets/spotlight/{case}.gif"'), 1)
                self.assertIn(f'media="(prefers-reduced-motion: reduce)" srcset="assets/spotlight/{case}.jpg"', feature)
            self.assertEqual(feature.count('width="50%"'), 2)
            self.assertEqual(feature.count('colspan="2"'), 1)
            self.assertNotIn("<b>#", feature)
            self.assertNotIn("assets/spotlight/", before + after)
            self.assertNotIn("openai.com/index/voyager/", before)
