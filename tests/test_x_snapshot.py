import unittest
from datetime import datetime

from scripts.catalog import load
from scripts.refresh import CN, merge_x_snapshot, targets


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.items = load()
        self.url = targets(self.items)["X"]["sonny-block"]
        self.pid = self.url.rsplit("/", 1)[1]
        self.now = datetime(2026, 12, 18, 10, tzinfo=CN)
        self.sample = dict(at=int(self.now.timestamp()) - 86400, likes=0)
        self.old = {"as_of": "2026-12-16", "observations": {"sonny-block": dict(
            url=self.url, published="2026-12-15", checked="2026-12-16", likes=9)}}

    def apply(self, sample):
        return merge_x_snapshot(self.items, self.old, {self.pid: sample}, self.now)

    def test_actual_day_zero_and_replay(self):
        self.old = self.apply(self.sample)
        row = self.old["observations"]["sonny-block"]
        self.assertEqual((row["checked"], row["likes"]), ("2026-12-17", 0))
        self.assertIs(self.apply(dict(self.sample, likes=30)), self.old)
        self.assertIs(self.apply(dict(self.sample, at=1)), self.old)

    def test_bad_samples(self):
        for bad in (dict(at=int(self.now.timestamp())+1), dict(likes=True),
                    dict(likes=-1), dict(text="private")):
            with self.assertRaises(ValueError):
                self.apply(dict(self.sample, **bad))

    def test_new_post_needs_original_time(self):
        self.old["observations"].clear()
        self.assertIs(self.apply(self.sample), self.old)
        result = self.apply(dict(self.sample, created_at="2026-12-14T18:00:00Z"))
        self.assertEqual(result["observations"]["sonny-block"]["published"], "2026-12-15")
        self.assertIs(merge_x_snapshot(self.items, self.old, {"99": self.sample}, self.now), self.old)
