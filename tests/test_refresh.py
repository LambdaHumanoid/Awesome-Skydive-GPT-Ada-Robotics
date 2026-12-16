import unittest
from datetime import datetime
from io import StringIO
from urllib.parse import parse_qs, urlsplit

from scripts.catalog import load, url_key, validate
from scripts.generate import freshness, outputs
from scripts.releases import releases, publication, check_releases
from scripts.refresh import CN, github, merge, read_json, targets, x_posts


class RefreshTests(unittest.TestCase):
    def setUp(self):
        self.items = load()
        self.plan = targets(self.items)
        self.x = next(x for x in self.items if x["id"] == "sonny-block")
        self.url = self.x["url"]
        self.time = datetime(2026, 12, 16, 10, tzinfo=CN)
        self.old = {"as_of": "2026-12-15", "observations": {
            self.x["id"]: dict(likes=1, published="2026-12-15", checked="2026-12-15", url=self.url)}}

    def test_preserve_unread_and_skip_identical(self):
        url = self.plan["GitHub"]["robo-panda"]
        updates = {url: dict(stars=9, published="2026-12-15")}
        new = merge(self.items, self.old, updates, self.time)
        self.assertEqual(new["observations"][self.x["id"]], self.old["observations"][self.x["id"]])
        self.assertEqual(merge(self.items, new, updates, self.time.replace(minute=15)), new)
        self.assertEqual(new["updated_at"], "2026-12-16T10:00:00+08:00")

    def test_refresh_preserves_and_upgrades_timing(self):
        self.old["observations"][self.x["id"]]["estimated_at"] = "2026-12-15T03:00:00+08:00"
        exact = "2026-12-15T03:25:00+08:00"
        updated = merge(self.items, self.old, {self.url: dict(likes=2, published_at=exact)}, self.time)
        again = merge(self.items, updated, {self.url: dict(likes=3)}, self.time)
        row = again["observations"][self.x["id"]]
        self.assertEqual(row["published_at"], exact)
        self.assertNotIn("estimated_at", row)

    def test_empty_ambiguous_or_wrong_data(self):
        for readings in ({}, {self.url: {"stars": 1}}, {self.url: {"likes": True}},
                         {self.url: {"likes": -1}}, {self.url: {"likes": None}},
                         {self.url + "?secret=unwanted": {"likes": 1}},
                         {self.url: {"likes": 1, "score": 99}}):
            with self.assertRaises(ValueError):
                merge(self.items, self.old, readings, self.time)
        with self.assertRaises(ValueError):
            read_json(StringIO('{"a": 1, "a": 2}'))

    def test_stars_from_canonical_public_github_only(self):
        url = self.plan["GitHub"]["robo-panda"]
        def fetch(endpoint):
            self.assertEqual(endpoint, "https://api.github.com/repos/vegetabledogzy/robo-panda")
            return dict(full_name="vegetabledogzy/robo-panda", stargazers_count=9,
                        private=False, created_at="2026-12-14T22:00:00Z")
        self.assertEqual(github([url, url + "/issues"], fetch), {url: {"stars": 9}})

    def test_branch_and_directory_keep_exact_url_and_feature_time(self):
        for key in ("pyrua-skydive", "robotenon-galbot", "roboparty-six-lifts"):
            url = self.plan["GitHub"][key]
            repo = "/".join(urlsplit(url).path.split("/")[1:3])

            def fetch(endpoint):
                self.assertEqual(endpoint, "https://api.github.com/repos/" + repo)
                return dict(full_name=repo, private=False, stargazers_count=12,
                            created_at="2020-01-01T00:00:00Z")

            counts = github([url], fetch)
            self.assertEqual(counts, {url: {"stars": 12}})
            now = datetime(2026, 12, 17, tzinfo=CN)
            new = merge(self.items, self.old, counts, now)
            expected = publication(releases()[key])
            self.assertEqual(expected["published"], "2026-12-16")
            self.assertTrue(expected.items() <= new["observations"][key].items())
            check_releases(self.items, new)
            with self.assertRaises(ValueError):
                merge(self.items, new, {url: dict(stars=99, published="2020-01-01")}, now)
            new["observations"][key]["published"] = "2020-01-01"
            with self.assertRaises(ValueError):
                check_releases(self.items, new)

    def test_reviewed_estimate_replaces_old_creation_date_and_survives_refresh(self):
        from unittest.mock import patch
        url = self.plan["GitHub"]["pyrua-skydive"]
        when = "2026-12-16T03:20:28Z"
        record = dict(url=url, estimated_at=when)
        self.old["observations"]["pyrua-skydive"] = dict(
            url=url, stars=10, published="2026-09-25", checked="2026-12-15",
            published_at="2026-09-25T16:04:11+08:00")
        with patch("scripts.releases.releases", return_value={"pyrua-skydive": record}):
            now = self.time.replace(hour=18)
            first = merge(self.items, self.old, {url: {"stars": 11}}, now)
            second = merge(self.items, first, {url: {"stars": 12}}, now)
            row = second["observations"]["pyrua-skydive"]
            self.assertNotIn("published_at", row)
            self.assertEqual(row["estimated_at"], "2026-12-16T11:20:28+08:00")
            self.assertEqual(row["published"], "2026-12-16")

    def test_github_linked_clips_do_not_repeat_repo_stars(self):
        self.assertNotIn("harness-push-t", self.plan["GitHub"])
        self.assertIn("skydive-robot-harness", self.plan["GitHub"])

    def test_no_repo_date_fallback_for_unreviewed_project(self):
        url = "https://github.com/example/new"
        self.assertEqual(github([url], lambda _: self.fail("unreviewed")), {})
        item = dict(self.x, id="new", url=url)
        with self.assertRaises(ValueError):
            merge([item], self.old, {url: dict(stars=3, published="2026-12-15")}, self.time)

    def test_x_batched_partial_response(self):
        calls = []
        def fetch(endpoint, token):
            ids = parse_qs(urlsplit(endpoint).query)["ids"][0].split(",")
            calls.append(len(ids))
            return {"data": [{"id": ids[0], "public_metrics": {"like_count": 7},
                              "created_at": "2026-12-15T16:03:00Z"}]}
        urls = ["https://x.com/author/status/" + str(n) for n in range(101)]
        rows = x_posts(urls, "fixture", fetch)
        self.assertEqual(calls, [100, 1])
        self.assertEqual(set(rows), {urls[0], urls[100]})
        self.assertEqual(rows[urls[0]], {"likes": 7, "published": "2026-12-16",
                                         "published_at": "2026-12-16T00:03:00+08:00"})

    def test_latest_link_changes_only_for_new_original_post(self):
        items = [self.x]
        before = freshness(items, "zh")
        new = merge(items, self.old, {self.url: {"likes": 999}}, self.time)
        for snapshot in [self.old, new]:
            self.assertIn(before, outputs(items, snapshot)["README.zh-CN.md"])
        self.assertIn("/elapsed.svg", before)
        later = dict(self.x, indexed_at=self.time.isoformat(), added="2026-12-16")
        self.assertEqual(freshness([*items, dict(later, kind="project")], "zh"), before)
        self.assertNotEqual(freshness([*items, dict(later, url="https://x.com/a/status/2")], "zh"), before)

    def test_latest_post_is_above_the_count_in_both_languages(self):
        newest = dict(self.x, id="latest", indexed_at=self.time.isoformat(), added="2026-12-16",
                      url="https://www.xiaohongshu.com/explore/6b20e0ee000000000901e750",
                      name="Latest demo", name_zh="最新演示")
        views = outputs([newest, self.x], {"as_of": "2026-12-16", "observations": {}}, checked=self.time.isoformat())
        for path, name, cadence in [("README.md", "Latest demo", "30 minutes"),
                                     ("README.zh-CN.md", "最新演示", "30 分钟")]:
            header = views[path].split("</div>", 1)[0]
            lang = "zh" if "zh-CN" in path else "en"
            timer = f"/{lang}/{int(self.time.timestamp())}/elapsed.svg"
            self.assertLess(header.index(timer), header.index("**2 "))
            self.assertIn('width="440"', header)
            self.assertIn('2026-12-16 10:00:00 UTC+8', header)
            self.assertIn(f'href="{newest["url"]}">{name}</a>', header)
            self.assertIn('alt="rednote"', header)
            self.assertIn(cadence, header)
            self.assertIn("<b>最近更新</b>" if lang == "zh" else "<b>Latest update</b>", header)

    def test_legacy_check_cannot_move_clock_or_change_layout(self):
        checked = dict(self.old, last_check=self.time.isoformat())
        views = outputs([self.x], checked)
        self.assertEqual(views, outputs([self.x], self.old))
        for path, lang in [("README.md", "en"), ("README.zh-CN.md", "zh")]:
            header = views[path].split("</div>", 1)[0]
            self.assertIn(freshness([self.x], lang), header)
            self.assertIn(f'href="{self.url}"', header)
        self.assertEqual(checked["observations"], self.old["observations"])

    def test_empty_pass_advances_only_clock(self):
        a = outputs([self.x], self.old, checked="2026-12-16T10:00:00+08:00")
        b = outputs([self.x], self.old, checked="2026-12-16T10:30:00+08:00")
        self.assertEqual({p for p in a if a[p] != b[p]}, {"README.md", "README.zh-CN.md"})
        for path in ("README.md", "README.zh-CN.md"):
            self.assertIn("10:30:00 UTC+8", b[path])
            self.assertIn(self.url, b[path])
            self.assertEqual([line for line in a[path].splitlines() if "elapsed.svg" not in line],
                             [line for line in b[path].splitlines() if "elapsed.svg" not in line])

    def test_urls_and_index_dates(self):
        self.assertEqual(url_key("https://twitter.com/a/status/123?s=7"),
                         url_key("https://x.com/b/status/123"))
        note = "6b20e0ee000000000901e750"
        self.assertEqual(url_key("https://www.xiaohongshu.com/explore/" + note),
                         url_key("https://www.xiaohongshu.com/search_result/" + note))
        entry = {k: v for k,v in self.x.items() if k not in {"id", "source", "thumbnail"}}
        validate(entry)
        with self.assertRaises(ValueError):
            validate(dict(entry, indexed_at="2026-12-16T02:10:00+08:00"))
