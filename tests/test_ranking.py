import json
import re
import unittest
from copy import deepcopy

from check import check_homepage_layout
from scripts.catalog import ROOT, load
from scripts.generate import outputs
from scripts.ranking import rank, score, source


def fixture(n=12):
    items = []
    observations = {}
    for i in range(n):
        key = f"fixture-{i:02}"
        url = f"https://x.com/author/status/{100+i}"
        items.append(dict(id=key, name=key, url=url, kind="video",
                          description={"en": "A recording"}, evidence={"demonstrated": url}))
        observations[key] = dict(url=url, published="2026-12-08", checked="2026-12-15", likes=i)
    return items, {"as_of": "2026-12-15", "observations": observations}


class RankingTests(unittest.TestCase):
    def test_domains(self):
        for host, expected in (("www.xiaohongshu.com", "小红书"), ("xhslink.com", "小红书"),
                               ("x.com", "X"), ("twitter.com", "X"), ("github.com", "GitHub"),
                               ("lab.github.io", "GitHub"), ("example.com", "Others"),
                               ("www.x.com.example.org", "Others"), ("notx.com", "Others")):
            self.assertEqual(source(f"https://{host}/p"), expected)

    def test_half_saturation_by_platform(self):
        for host, metric, count in (("github.com", "stars", 10), ("x.com", "likes", 100),
                                    ("twitter.com", "likes", 100),
                                    ("xiaohongshu.com", "likes", 200), ("example.org", "likes", 200)):
            with self.subTest(host=host):
                items, snapshot = fixture(1)
                url = f"https://{host}/author/demo"
                items[0]["url"] = items[0]["evidence"]["demonstrated"] = url
                row = snapshot["observations"][items[0]["id"]]
                row.pop("likes")
                row.update(url=url, published=snapshot["as_of"], **{metric: count})
                self.assertEqual(rank(items, snapshot)[0]["heat"]["score"], 60.0)

    def test_verified_open_source_bonus_is_shared_once(self):
        items, snap = fixture(3)
        project, clip, other = items
        project.update(kind="project", url="https://github.com/test/arm")
        clip.update(project=project["id"], links={"code": project["url"]})
        other.update(url="https://github.com/test/other")
        for item in (project, other):
            snap["observations"][item["id"]] = dict(
                url=item["url"], stars=10, checked=snap["as_of"], published=snap["as_of"])
        snap["observations"][clip["id"]].update(likes=100, published=snap["as_of"])
        review = dict(url=project["url"], license="MIT", source="arm.py",
                      instructions="README.md", checked=snap["as_of"])
        base = rank(items, snap, reviews={})
        for reviews in ({project["id"]: review}, {clip["id"]: review},
                        {project["id"]: review, clip["id"]: review}):
            records = rank(items, snap, reviews=reviews)
            self.assertEqual([x["heat"]["score"] for x in records], [66, 66, 60])
            self.assertEqual(sum("rank" in x["heat"] for x in records[:2]), 1)
            self.assertNotIn("open_source_factor", records[2]["heat"])
            self.assertEqual(records[1]["heat"]["count"], 100)
        wrong = {project["id"]: dict(review, url="https://github.com/test/replaced")}
        self.assertEqual(rank(items, snap, reviews=wrong), base)
        with self.assertRaisesRegex(ValueError, "incomplete"):
            rank(items, snap, reviews={project["id"]: dict(review, license="")})

    def test_social_weight_does_not_shrink_with_sample_size(self):
        for platform, k in (("X", 100), ("小红书", 200)):
            for copies in (1, 100):
                pool = sorted([0, k, 2*k, 3*k] * copies)
                self.assertAlmostEqual(score(pool, k, 0, 0, platform=platform),
                                       20 + 40 * (1.5/4 + 0.5))
                self.assertEqual(score(pool, 0, 0, 0, platform=platform), 20)
                self.assertAlmostEqual(score(pool, k, 7, 0, platform=platform),
                                       score(pool, k, 0, 0, platform=platform) / 2)

    def test_elapsed_hours_across_midnight(self):
        items, snap = fixture(2)
        snap["updated_at"] = "2026-12-15T00:30:00+08:00"
        older, newer = snap["observations"].values()
        older.update(likes=100, published="2026-12-14", published_at="2026-12-14T15:30:00Z")
        newer.update(likes=100, published="2026-12-15", estimated_at=snap["updated_at"])
        a, b = rank(items, snap)
        self.assertEqual(a["heat"]["score"], round(60 * 2**(-1/168), 1))
        self.assertEqual(b["heat"]["score"], 60)
        self.assertEqual(b["heat"]["rank"], 1)
        for invalid in ("2026-12-15T01:00:00+08:00", "2026-12-15T00:30:00",
                        "2026-12-14T23:30:00+08:00"):
            newer["estimated_at"] = invalid
            with self.assertRaises(ValueError):
                rank(items, snap)

    def test_date_only_fallback_and_ambiguous_times(self):
        items, snap = fixture(1)
        snap["updated_at"] = "2026-12-15T18:00:00+08:00"
        row = snap["observations"]["fixture-00"]
        row.update(likes=100, published="2026-12-15")
        self.assertEqual(rank(items, snap)[0]["heat"]["score"], round(60 * 2**(-6/168), 1))
        snap["updated_at"] = "2026-12-15T08:00:00+08:00"
        self.assertEqual(rank(items, snap)[0]["heat"]["score"], 60)
        row.update(published_at=snap["updated_at"], estimated_at=snap["updated_at"])
        with self.assertRaises(ValueError):
            rank(items, snap)

    def test_decay_and_ties(self):
        pool = [1, 5, 5, 19]
        points = score(pool, 5, 0, 0)
        self.assertAlmostEqual(points, 20 + 80 * (2 + 5 * 5 / 205) / 9)
        self.assertAlmostEqual(score(pool, 5, 7, 2), points / 2)
        self.assertAlmostEqual(score(pool, 5, 7, 9), points / 4)
        self.assertLess(score(pool, 1, 0, 0), points)
        self.assertGreater(score(pool, 19, 0, 0), points)

    def test_only_ten_large_cards_and_other_titles_are_compact(self):
        items, snapshot = fixture()
        for item in items:
            item["image"] = f'assets/frames/{item["id"]}.jpg'
        views = outputs(items, snapshot)
        for page in ("README.md", "README.zh-CN.md"):
            text = views[page]
            self.assertEqual(text.split("</table>", 1)[0].count('valign="top"'), 10)
            self.assertEqual(text.split("</table>", 1)[0].count('width="100%"'), 10)
            self.assertEqual(text.count('align="bottom"></a><br><b>#'), 10)
            self.assertEqual(text.count('width="112"'), 2)
            self.assertEqual(text.count('<td align="right"'), 2)
            self.assertEqual(text.count('alt="X"'), 12)
            self.assertIn("#01", text)
            self.assertIn("#12", text)
            self.assertLess(text.index("fixture-11"), text.index("fixture-00"))

    def test_no_generated_fallback_for_missing_media(self):
        items, snapshot = fixture()
        for name, text in outputs(items, snapshot).items():
            if name.startswith("README"):
                self.assertNotIn('width="100%"', text.split('## GPT-Ada', 1)[0])
                self.assertNotIn('width="112"', text)
                self.assertIn('href="https://x.com/author/status/111"', text)
                self.assertNotIn('assets/mini/', text)
                self.assertNotIn('assets/skydive-robotics.jpg', text)

    def test_same_thumbnail_follows_an_entry_into_the_top_ten(self):
        items, snapshot = fixture(11)
        for item in items:
            item["image"] = f'assets/frames/{item["id"]}.jpg'
        items[0]["thumbnail"] = "assets/thumbnails/fixture-00.jpg"
        for count, width in [(0, "112"), (999, "100%")]:
            snapshot["observations"]["fixture-00"]["likes"] = count
            views = outputs(items, snapshot)
            for page in ("README.md", "README.zh-CN.md"):
                self.assertIn(f'src="assets/thumbnails/fixture-00.jpg" width="{width}"', views[page])
                self.assertNotIn('src="assets/frames/fixture-00.jpg"', views[page])

    def test_compact_previews_follow_titles_and_translated_descriptions(self):
        items, snapshot = fixture(0)
        for kind in ("project", "video", "prompt"):
            items.append(dict(id=kind, kind=kind, name=f"{kind} title", url=f"https://example.org/{kind}",
                              image=f"assets/frames/{kind}.jpg", evidence={"instructions": "https://example.org"},
                              environment=["simulation"], description={"en": "Watch <this>", "zh": "查看演示"}))
        views = outputs(items, snapshot)
        for page, caption in (("README.md", "Watch &lt;this&gt;"), ("README.zh-CN.md", "查看演示")):
            for item in items:
                row = next(line for line in views[page].splitlines() if item["image"] in line)
                left, right = row.split('<td align="right"')
                self.assertIn(item["name"], left)
                self.assertIn(caption, left)
                self.assertIn(item["image"], right)
                self.assertIn(f'href="{item["url"]}"', right)

    def test_reference_sections_never_render_images(self):
        items, snapshot = fixture(0)
        for kind in ("paper", "benchmark", "guide", "tool", "dataset"):
            url = f"https://github.com/test/{kind}"
            items.append(dict(id=kind, name=kind, kind=kind, url=url, evidence={"related": url},
                              image=f"https://raw.githubusercontent.com/test/{kind}/main/preview.png",
                              description={"en": f"Read about {kind}.", "zh": f"介绍 {kind}。"}))
        views = outputs(items, snapshot)
        for page, desc in (("README.md", "Read about {}."), ("README.zh-CN.md", "介绍 {}。")):
            text = views[page]
            self.assertNotIn("<img", text.split("## GPT-Ada", 1)[1].split("</table>", 1)[1])
            self.assertNotIn("preview.png", text)
            self.assertEqual(text.count("`GitHub`"), len(items))
            for item in items:
                self.assertIn(f'[{item["name"]}]({item["url"]})', text)
                self.assertIn("<br>\n  " + desc.format(item["kind"]), text)

    def test_only_fresh_cards_with_previews_enter_board(self):
        items, snapshot = fixture()
        for item in items:
            item["image"] = f'assets/frames/{item["id"]}.jpg'
        items[11].pop("image")
        snapshot["observations"][items[10]["id"]]["checked"] = "2026-12-12"
        snapshot["observations"][items[9]["id"]]["checked"] = "2026-12-13"
        views = outputs(items, snapshot)
        check_homepage_layout(views)
        for page in ("README.md", "README.zh-CN.md"):
            board, rest = views[page].split("</table>", 1)
            self.assertEqual(board.count('width="100%"'), 10)
            self.assertIn(items[9]["url"], board)
            for i in (10, 11):
                self.assertNotIn(items[i]["url"], board)
                self.assertIn(items[i]["url"], rest)
            self.assertIn("#11", rest)
            self.assertIn("#12", rest)

    def test_short_board_and_reversible_holds(self):
        items, snapshot = fixture(2)
        items[0]["image"] = "assets/frames/fixture-00.jpg"
        views = outputs(items, snapshot)
        check_homepage_layout(views)
        self.assertEqual(views["README.md"].split("</table>", 1)[0].count('valign="top"'), 1)
        items[1]["image"] = "assets/frames/fixture-01.jpg"
        for reason in ("deleted", "private", "missing", "broken-preview"):
            held = rank(items, snapshot, holds={items[1]["url"]: reason})
            self.assertEqual(held[0]["heat"]["rank"], 1)
            self.assertEqual(held[1]["heat"]["count"], 1)
        self.assertEqual(rank(items, snapshot, holds={})[1]["heat"]["rank"], 1)

    def test_more_expands_in_batches_without_hiding_other_sections(self):
        for total, sizes in [(11, [1]), (30, [20]), (31, [20, 1]), (50, [20, 20]),
                             (51, [20, 20, 1]), (81, [20, 20, 20, 11])]:
            items, snapshot = fixture(total)
            for item in items:
                item["image"] = f'assets/frames/{item["id"]}.jpg'
            views = outputs(items, snapshot)
            for path, title in (("README.md", "More projects and recordings"),
                                ("README.zh-CN.md", "更多项目与演示")):
                with self.subTest(total=total, path=path):
                    text = views[path]
                    section = text.split("## " + title, 1)[1].split("\n## ", 1)[0]
                    tables = re.findall(r"<table>(.*?)</table>", section, re.S)
                    self.assertEqual([t.count("<tr>") for t in tables], sizes)
                    self.assertEqual(section.count('<td align="right"'), total - 10)
                    self.assertEqual([int(n) for n in re.findall(r"<b>#(\d+) ", section)],
                                     list(range(11, total + 1)))
                    self.assertEqual(section.count("<details>"), len(sizes) - 1)
                    self.assertEqual(section.count("</details>"), len(sizes) - 1)
                    self.assertNotIn("</details>", section.rsplit("</table>", 1)[0])
                    for i, table in enumerate(tables):
                        self.assertEqual(section[:section.index(table)].count("<details>"), i)
                    if len(sizes) > 1:
                        label = (f"Show {sizes[-1]} more" if path == "README.md"
                                 else f"查看更多（{sizes[-1]} 条）")
                        self.assertIn(f"<summary><b>{label}</b></summary>", section)

    def test_publish_check_rejects_a_single_column_regression(self):
        items, snapshot = fixture()
        for item in items:
            item["image"] = f'assets/frames/{item["id"]}.jpg'
        views = outputs(items, snapshot)
        for page in ("README.md", "README.zh-CN.md"):
            broken = dict(views)
            broken[page] = views[page].replace('width="50%"', 'colspan="2"', 1)
            with self.assertRaisesRegex(ValueError, "two equal-width cards"):
                check_homepage_layout(broken)

    def test_equal_signals_are_stable_and_share_one_rank_per_project(self):
        items, snapshot = fixture(3)
        for row in snapshot["observations"].values():
            row["likes"] = 7
        for item in items[:2]:
            item["project"] = "one-platform"
        self.assertEqual([x["heat"].get("rank") for x in rank(list(reversed(items)), snapshot)],
                         [2, None, 1])

    def test_stale_missing_and_scripted_are_unranked(self):
        items, snap = fixture(5)
        snap["observations"]["fixture-00"].update(published="2026-11-01", checked="2026-11-30")
        del snap["observations"]["fixture-01"]
        items[2]["evidence"] = {"scripted": items[2]["url"]}
        items[3]["evidence"] = {"related": items[3]["url"]}
        result = rank(items, snap)
        self.assertTrue(all("heat" not in x for x in result[:4]))
        self.assertEqual(result[4]["heat"]["rank"], 1)

    def test_counts_cannot_be_attached_to_unrelated_links(self):
        items, snap = fixture(1)
        for changes in ({"likes": -1}, {"likes": True}, {"checked": "2026-12-16"},
                        {"published": "2026-12-17"}, {"url": "https://example.org"},
                        {"stars": 15}, {"score": 99}):
            bad = deepcopy(snap)
            bad["observations"]["fixture-00"].update(changes)
            with self.assertRaises(ValueError):
                rank(items, bad)

    def test_source_normalization_is_independent(self):
        items, snap = fixture(3)
        row = snap["observations"]["fixture-02"]
        items[2]["url"] = row["url"] = "https://github.com/test/repo"
        row["stars"] = row.pop("likes")
        snap["observations"]["fixture-01"]["likes"] = 50
        mixed = rank(items, snap)[2]["heat"]
        isolated = rank(items[2:], snap)[0]["heat"]
        self.assertEqual(mixed["score"], isolated["score"])
        self.assertEqual(mixed["metric"], "stars")
        self.assertEqual((mixed["rank"], isolated["rank"]), (2, 1))

    def test_all_catalog_records_are_attributed(self):
        data = json.loads(outputs(load())["data/resources.json"])
        self.assertTrue(all(x["source_platform"] == source(x["url"]) for x in data))
        self.assertTrue((ROOT / "data/heat.json").is_file())
