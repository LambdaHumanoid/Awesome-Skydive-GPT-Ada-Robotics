"""Collect public counts and merge verified observations into data/heat.json."""
import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

CN = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "data/heat.json"


def read_json(stream):
    def unique(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError("Duplicate key in counts or snapshot")
            out[k] = v
        return out
    return json.load(stream, object_pairs_hook=unique)


def targets(items):
    from scripts.ranking import eligible, source
    groups = {}
    for item in items:
        if eligible(item):
            # A repository's stars belong to one work, never to each linked clip.
            if source(item["url"]) == "GitHub" and item.get("project"):
                continue
            url = item["url"]
            key = {"小红书": "rednote"}.get(source(url), source(url))
            groups.setdefault(key, {})[item["id"]] = url
    return groups


def get_json(url, bearer=None):
    headers = {"Accept": "application/json", "User-Agent": "awesome-skydive-gpt-ada-robotics/1"}
    if bearer:
        headers["Authorization"] = "Bearer " + bearer
    with urlopen(Request(url, headers=headers), timeout=10) as resp:
        return json.load(resp)


def github(urls, fetch=get_json):
    from scripts.releases import releases
    reviewed = {r["url"] for r in releases().values()}
    out = {}
    for url in urls:
        if url not in reviewed:
            print(f"Skipping GitHub URL pending release review: {url}", file=sys.stderr)
            continue
        name = "/".join(urlsplit(url).path.split("/")[1:3])
        try:
            data = fetch("https://api.github.com/repos/" + name)
            if data["full_name"].lower() != name.lower() or data.get("private", True):
                continue
            out[url] = {"stars": data["stargazers_count"]}
        except (KeyError, ValueError, URLError, TimeoutError) as exc:
            print(f"GitHub unavailable for {name}: {type(exc).__name__}", file=sys.stderr)
            if getattr(exc, "code", 0) in (403, 429):
                break
    return out


def x_posts(urls, token, fetch=get_json):
    if not token:
        raise ValueError("X_BEARER_TOKEN required for the optional paid X API")
    ids = {}
    for url in urls:
        match = re.fullmatch(r"https://(?:www\.)?(?:x|twitter)\.com/\w+/status/(\d+)/?", url)
        if match:
            ids[match[1]] = url
    out = {}
    for start in range(0, len(ids), 100):
        batch = list(ids)[start:start+100]
        fields = {"ids": ",".join(batch), "tweet.fields": "public_metrics,created_at"}
        try:
            response = fetch("https://api.x.com/2/tweets?" + urlencode(fields), token)
        except (ValueError, URLError, TimeoutError) as exc:
            print("X unavailable: " + type(exc).__name__, file=sys.stderr)
            break
        for post in response.get("data", []):
            if post.get("id") not in batch:
                continue
            try:
                created = datetime.fromisoformat(post["created_at"].replace("Z", "+00:00"))
                out[ids[post["id"]]] = {
                    "likes": post["public_metrics"]["like_count"],
                    "published": created.astimezone(CN).date().isoformat(),
                    "published_at": created.astimezone(CN).isoformat(),
                }
            except (KeyError, ValueError):
                continue
    return out


def merge(items, old, readings, now):
    from scripts.ranking import day, rank
    if now.tzinfo is None:
        raise ValueError("Timezone required")
    now = now.astimezone(CN).replace(microsecond=0)
    today = now.date().isoformat()
    if old["as_of"] > today or ("updated_at" in old and
            datetime.fromisoformat(old["updated_at"]) > now):
        raise ValueError("Cannot overwrite newer data")
    groups = targets(items)
    lookup = {url: (i, platform) for platform, entries in groups.items()
              for i, url in entries.items()}
    if not isinstance(readings, dict) or not readings:
        raise ValueError("No verified readings")
    from scripts.releases import publication, releases
    reviewed = releases()
    rows = dict(old["observations"])
    for url, entry in readings.items():
        if url not in lookup or urlsplit(url).query or urlsplit(url).fragment:
            raise ValueError("Expected an exact, public catalog URL without parameters")
        key, platform = lookup[url]
        field = "stars" if platform == "GitHub" else "likes"
        if (not isinstance(entry, dict) or field not in entry
                or set(entry) - {field, "published", "published_at", "estimated_at"}
                or {"published_at", "estimated_at"} <= entry.keys()):
            raise ValueError(f"{key}: expected {field} and optional publication date")
        prev = rows.get(key, {})
        if prev and prev["url"] != url:
            raise ValueError(f"{key}: source changed, review manually")
        if type(entry[field]) is not int or entry[field] < 0:
            raise ValueError(f"{key}: invalid count")
        if platform == "GitHub":
            review = reviewed.get(key)
            if not review or review["url"] != url:
                raise ValueError(f"{key}: review GitHub feature publication first")
            timing = publication(review)
            if any(k not in timing or entry[k] != timing[k] for k in entry if k != field):
                raise ValueError(f"{key}: conflicting GitHub feature publication")
            # Never inherit a creation date or stale estimate from a count provider.
            rows[key] = dict(url=url, checked=today, stars=entry[field], **timing)
            continue
        published = entry.get("published", prev.get("published"))
        if day(published).isoformat() != published or (prev and published != prev["published"]):
            raise ValueError(f"{key}: review publication date")
        # Counts-only refreshes must retain prior timing. Exact times supersede estimates.
        timing = {}
        for name in ("published_at", "estimated_at"):
            if name in entry or name in prev:
                timing[name] = entry.get(name, prev.get(name))
                break
        rows[key] = dict(url=url, published=published, checked=today, **{field: entry[field]}, **timing)
    if rows == old["observations"] and old["as_of"] == today and "updated_at" in old:
        return old
    updated = {"as_of": today, "updated_at": now.isoformat(), "observations": rows}
    rank(items, updated)
    return updated


def merge_x_snapshot(items, old, metrics, now):
    """Import only newer, dated public X counts. No network or credentials."""
    from scripts.ranking import rank
    if not isinstance(metrics, dict) or now.tzinfo is None:
        raise ValueError("Expected a metrics map and timezone-aware clock")
    readings, dates = {}, {}
    for key, url in targets(items).get("X", {}).items():
        match = re.fullmatch(r"https://x\.com/\w+/status/([0-9]+)", url)
        if not match or match[1] not in metrics:
            continue
        sample = metrics[match[1]]
        if not isinstance(sample, dict) or set(sample) not in (
                {"at", "likes"}, {"at", "likes", "created_at"}):
            raise ValueError(f"{key}: invalid sample")
        at, likes = sample["at"], sample["likes"]
        if (type(at) is not int or not 0 < at <= now.timestamp()
                or type(likes) is not int or likes < 0):
            raise ValueError(f"{key}: invalid sample time or likes")
        observed = datetime.fromtimestamp(at, CN)
        checked = observed.date().isoformat()
        prev = old["observations"].get(key)
        entry = {"likes": likes}
        if prev:
            if prev["url"] != url:
                raise ValueError(f"{key}: review changed URL")
            if checked <= prev["checked"]:
                continue
        else:
            if not sample.get("created_at"):
                continue
            created = datetime.fromisoformat(str(sample["created_at"]).replace("Z", "+00:00"))
            if created.tzinfo is None or created > observed:
                raise ValueError(f"{key}: invalid publication time")
            created = created.astimezone(CN).replace(microsecond=0)
            entry.update(published=created.date().isoformat(), published_at=created.isoformat())
        readings[url] = entry
        dates[key] = checked
    if not readings:
        return old
    updated = merge(items, old, readings, now)
    for key, date in dates.items():
        updated["observations"][key]["checked"] = date
    rank(items, updated)
    return updated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["plan", "github", "x", "apply", "x-snapshot"])
    parser.add_argument("files", nargs="*")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.mode in ("github", "x"):
        plan = read_json(sys.stdin)
        result = (github(plan.get("GitHub", {}).values()) if args.mode == "github"
                  else x_posts(plan.get("X", {}).values(), os.getenv("X_BEARER_TOKEN")))
        print(json.dumps(result, indent=2))
        return
    from scripts.catalog import load
    items = load()
    if args.mode == "plan":
        print(json.dumps(targets(items), indent=2, ensure_ascii=False))
        return
    counts = {}
    for path in args.files:
        with open(path, encoding="utf-8") as fp:
            entries = read_json(fp)
        if not isinstance(entries, dict) or set(entries).intersection(counts):
            raise ValueError("Invalid or conflicting source data")
        counts.update(entries)
    with SNAPSHOT.open(encoding="utf-8") as fp:
        old = read_json(fp)
    now = datetime.now(CN).replace(microsecond=0)
    if args.mode == "x-snapshot":
        if args.files:
            raise ValueError("Pipe only the offline metrics map on stdin")
        updated = merge_x_snapshot(items, old, read_json(sys.stdin), now)
        changed = [k for k, v in updated["observations"].items()
                   if old["observations"].get(k) != v]
        print(f"X snapshot: {len(changed)} updated", *changed)
    else:
        updated = merge(items, old, counts, now)
    for name, group in (targets(items).items() if counts else ()):
        missed = [key for key, url in group.items() if url not in counts]
        print(f"{name}: {len(group)-len(missed)}/{len(group)} verified", *missed)
    if updated == old:
        print("No data changes")
        return
    if args.write:
        with tempfile.NamedTemporaryFile("w", dir=SNAPSHOT.parent, delete=False,
                                         encoding="utf-8") as fp:
            json.dump(updated, fp, indent=2, ensure_ascii=False)
            fp.write("\n")
        os.replace(fp.name, SNAPSHOT)
    print("Updated" if args.write else "Dry run", updated["updated_at"])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
