"""Contract: a story from an aggregator credits the site it links to, and other sources keep their own name."""

import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "skills" / "newspaper" / "riffle_items.py"
spec = importlib.util.spec_from_file_location("riffle_items", PATH)
riffle_items = importlib.util.module_from_spec(spec)
spec.loader.exec_module(riffle_items)


def test_aggregator_story_credits_the_linked_site() -> None:
    assert riffle_items.credit("Hacker News · security", "https://www.seriot.ch/security/x.html") == "seriot.ch via Hacker News"


def test_discussion_without_a_link_credits_the_aggregator() -> None:
    assert riffle_items.credit("Hacker News · dev and AI", "https://news.ycombinator.com/item?id=1") == "Hacker News"


def test_other_sources_keep_their_name() -> None:
    assert riffle_items.credit("The Hacker News: dev stack", "https://thehackernews.com/a.html") == "The Hacker News: dev stack"
