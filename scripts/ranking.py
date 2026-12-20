"""Deterministic snapshot ranking. Inputs are public counts, never arbitrary weights in a PR."""
import json
from bisect import bisect_left, bisect_right
from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

HOSTS = {
    "X": ("x.com", "twitter.com"),
    "小红书": ("xiaohongshu.com", "xhslink.com", "rednote.com"),
    "GitHub": ("github.com", "github.io"),
}
CN = timezone(timedelta(hours=8))
TOP_N = 10
OPEN_SOURCE_FACTOR = 1.10
HALF_SATURATION = {"GitHub": 10, "X": 100, "小红书": 200, "Others": 200}
REVIEWS = Path(__file__).resolve().parents[1] / "data/open-source.json"


def source(url):
    host = urlsplit(url).hostname or ""
    for name, domains in HOSTS.items():
        if any(host == d or host.endswith("." + d) for d in domains):
            return name
    return "Others"


def day(value):
    if not isinstance(value, str):
        raise ValueError("heat dates must be YYYY-MM-DD")
    return date.fromisoformat(value)


def timestamp(value, expected_day):
    if not isinstance(value, str):
        raise ValueError("Expected an ISO timestamp")
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.tzinfo is None or instant.astimezone(CN).date() != expected_day:
        raise ValueError("Timestamp needs an offset and must match the UTC+8 date")
    return instant.astimezone(CN)


def eligible(item):
    return (item["kind"] in {"project", "video", "experiment", "failure"}
            and not {"related", "scripted"}.intersection(item["evidence"]))


def score(pool, count, age, stale, *, platform="Others"):
    """Age is fractional days. Social likes and platform percentile have equal weight."""
    mid = (bisect_left(pool, count) + bisect_right(pool, count)) / 2
    half_saturation = HALF_SATURATION[platform]
    absolute = count / (count + half_saturation)
    if not count:
        signal = 0
    elif platform in {"X", "小红书"}:
        signal = (mid / len(pool) + absolute) / 2
    else:
        signal = (mid + 5 * absolute) / (len(pool) + 5)
    return (20 + 80 * signal) * 2 ** (-(age + max(0, stale - 2)) / 7)


def verified_works(items, reviews):
    """Match reviewed code to the catalog, never infer a license from the host."""
    works = set()
    for item in items:
        review = reviews.get(item["id"])
        if not review or not eligible(item):
            continue
        url = item["url"] if item["kind"] == "project" else item.get("links", {}).get("code")
        if url != review["url"]:
            continue
        if not all(review.get(field) for field in ("license", "source", "instructions")):
            raise ValueError(f"{item['id']}: incomplete open-source review")
        day(review["checked"])
        works.add(item.get("project", item["id"]))
    return works


def board_entries(records, holds=None):
    """Select eligible representatives in score order, before numbering cards."""
    if holds is None:
        holds = json.loads(REVIEWS.with_name("board-holds.json").read_text(encoding="utf-8"))
    if not isinstance(holds, dict) or any(reason not in ("deleted", "private", "missing",
                                                         "broken-preview") for reason in holds.values()):
        raise ValueError("Invalid board hold reason")
    cards = []
    for item in records:
        heat = item.get("heat", {})
        if "rank" not in heat or not item.get("image") or item["url"] in holds:
            continue
        if (day(heat["as_of"]) - day(heat["checked"])).days <= 2:
            cards.append(item)
            if len(cards) == TOP_N:
                break
    return cards


def rank(items, snapshot, *, reviews=None, holds=None):
    if reviews is None:
        reviews = json.loads(REVIEWS.read_text(encoding="utf-8"))
    items = list(items)
    open_works = verified_works(items, reviews)
    today = day(snapshot["as_of"])
    as_at = (timestamp(snapshot["updated_at"], today) if "updated_at" in snapshot
             else datetime.combine(today, time(12), CN))
    observations = snapshot["observations"]
    if not isinstance(observations, dict):
        raise ValueError("heat observations must be keyed by entry ID")
    pools = defaultdict(list)
    candidates = []
    enriched = []
    for item in items:
        platform = source(item["url"])
        record = dict(item, source_platform=platform)
        enriched.append(record)
        if not eligible(item) or item["id"] not in observations:
            continue
        row = observations[item["id"]]
        metric = "stars" if platform == "GitHub" else "likes"
        keys = {"url", "published", "checked", metric}
        if (not isinstance(row, dict) or row.get("url") != item["url"]
                or set(row) not in (keys, keys | {"published_at"}, keys | {"estimated_at"})):
            raise ValueError(f"{item['id']}: check heat URL and required fields {sorted(keys)}")
        count = row[metric]
        published, checked = day(row["published"]), day(row["checked"])
        if type(count) is not int or count < 0 or not published <= checked <= today:
            raise ValueError(f"{item['id']}: invalid public count or dates")
        timing = {key: row[key] for key in ("published_at", "estimated_at") if key in row}
        if timing:
            posted = timestamp(next(iter(timing.values())), published)
            if posted > as_at:
                raise ValueError(f"{item['id']}: publication after snapshot")
        else:
            # Date-only records use local noon, capped at the snapshot time.
            posted = min(as_at, datetime.combine(published, time(12), CN))
        age = (as_at - posted).total_seconds() / 86400
        stale = (today - checked).days
        if stale > 14:
            continue
        record["heat"] = dict(metric=metric, count=count, published=row["published"],
                              checked=row["checked"], as_of=snapshot["as_of"], **timing)
        pools[platform].append(count)
        candidates.append((record, count, age, stale))
    for pool in pools.values():
        pool.sort()
    ordered = []
    for record, count, age, stale in candidates:
        platform = record["source_platform"]
        points = score(pools[platform], count, age, stale, platform=platform)
        if record.get("project", record["id"]) in open_works:
            points *= OPEN_SOURCE_FACTOR
            record["heat"]["open_source_factor"] = OPEN_SOURCE_FACTOR
        record["heat"]["score"] = round(points, 1)
        ordered.append((-points, age, record["id"], record))
    # A project's best recording can represent it. Never sum reposts or trials.
    seen = set()
    representatives = []
    for _, _, _, record in sorted(ordered):
        work = record.get("project", record["id"])
        if work not in seen:
            seen.add(work)
            record["heat"]["rank"] = len(seen)
            representatives.append(record)
    cards = board_entries(representatives, holds)
    promoted = {item["id"] for item in cards}
    rest = [item for item in representatives if item["id"] not in promoted]
    for position, record in enumerate(cards + rest, 1):
        record["heat"]["rank"] = position
    return enriched
