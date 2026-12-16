"""Reviewed GitHub releases. A repository's age is not a feature's age."""
import json
import re
from datetime import datetime
from pathlib import Path

from scripts.ranking import CN

RELEASES = Path(__file__).resolve().parents[1] / "data/github-releases.json"


def publication(review):
    """Return snapshot fields for one reviewed feature publication."""
    timing = set(review) & {"published_at", "estimated_at"}
    if len(timing) != 1:
        raise ValueError("Expected one reviewed GitHub publication time")
    field = timing.pop()
    value = review[field]
    if not isinstance(value, str):
        raise ValueError("Expected a timezone-aware feature timestamp")
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.tzinfo is None:
        raise ValueError("GitHub feature timestamps require an offset")
    instant = instant.astimezone(CN)
    return {"published": instant.date().isoformat(), field: instant.isoformat()}


def releases():
    reviews = json.loads(RELEASES.read_text(encoding="utf-8"))
    seen = set()
    for key, review in reviews.items():
        url = review["url"]
        match = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)(?:/(?:tree|blob)/[\w./-]+)?", url, re.ASCII)
        if not match or url in seen:
            raise ValueError(f"{key}: invalid or duplicate GitHub URL")
        seen.add(url)
        repo = "https://github.com/" + match[1]
        if not re.fullmatch(re.escape(repo) + r"/commit/[a-f0-9]{40}", review["commit"]):
            raise ValueError(f"{key}: expected a pinned commit in the same repository")
        if not review.get("basis"):
            raise ValueError(f"{key}: missing release evidence")
        publication(review)
    return reviews


def check_releases(items, snapshot):
    reviews = releases()
    catalog = {item["id"]: item["url"] for item in items}
    for key, review in reviews.items():
        if catalog.get(key) != review["url"]:
            raise ValueError(f"{key}: GitHub release does not match the catalog")
    for key, row in snapshot["observations"].items():
        if "stars" not in row:
            continue
        review = reviews.get(key)
        if not review or review["url"] != row["url"] or not publication(review).items() <= row.items():
            raise ValueError(f"{key}: check GitHub feature publication against the review log")
