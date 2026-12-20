"""Contract: a patch box lists vulnerabilities one row each, with a status, a fix and other reports of the same vulnerability."""

import json
import subprocess
import sys
from pathlib import Path

GAZETTE = Path(__file__).resolve().parents[1] / "skills" / "newspaper" / "gazette.py"


def item(n: int) -> dict:
    # Items 3 and 4 come from the same wire, as two outlets often report one advisory.
    return {"id": str(n), "section": "security", "title": f"Advisory number {n}", "url": f"https://example.com/{n}", "summary": "",
            "published_at": "2026-12-17T08:00:00+00:00", "source": "Wire" if n in (3, 4) else f"Source {n}", "kind": "article"}


def render(tmp_path: Path, box: dict) -> subprocess.CompletedProcess:
    (tmp_path / "items.json").write_text(json.dumps({"fetched": "2026-12-19T12:00:00+00:00", "days": 8, "items": [item(n) for n in range(1, 11)]}))
    (tmp_path / "picks.json").write_text(json.dumps({
        "title": "Test", "issue": "No. 1", "motto": "m", "colophon": "c",
        "editions": [{"section": "security", "title": "Security", "banner": "b", "lead": {"item": "1", "body": "body"}, "flow": [box]}]}))
    out = tmp_path / "out" / "index.html"
    args = [sys.executable, "-I", str(GAZETTE), "render", str(tmp_path / "items.json"), str(tmp_path / "picks.json"), str(out)]
    return subprocess.run(args, capture_output=True, text=True)


def patch(*rows: dict) -> dict:
    return {"box": "patch", "title": "Patch now", "note": "Things you run, under attack.", "rows": list(rows)}


ROW = {"head": "Linux kernel", "text": "Any local user becomes root.", "item": "2", "status": "public exploit",
       "fix": "6.12.122, or block the tls module", "also": ["3"]}


def test_patch_row_shows_status_fix_and_every_report(tmp_path: Path) -> None:
    done = render(tmp_path, patch(ROW, {"head": "Gitea", "text": "A user can run commands on the server.", "item": "4"}))
    assert done.returncode == 0, done.stderr
    page = (tmp_path / "out" / "index.html").read_text()
    assert 'class="card box patch"' in page
    assert '<span class="sticker warn" title="Status of the vulnerability">public exploit</span>' in page
    assert "Fix: 6.12.122, or block the tls module" in page
    assert 'href="https://example.com/3"' in page
    # A row without status or fix renders without them.
    gitea = page[page.index(">Gitea<"):]
    gitea = gitea[:gitea.index("</li>")]
    assert "sticker" not in gitea and "Fix:" not in gitea
    # The other report counts as shown, so a later issue cannot run it again.
    covered = {entry["url"] for entry in json.loads((tmp_path / "out" / "covered.json").read_text())["items"]}
    assert {"https://example.com/2", "https://example.com/3", "https://example.com/4"} <= covered


def test_unknown_status_stops_the_build(tmp_path: Path) -> None:
    done = render(tmp_path, patch({**ROW, "status": "scary"}))
    assert done.returncode != 0 and "status must be one of" in done.stderr


def test_other_boxes_take_no_patch_fields(tmp_path: Path) -> None:
    done = render(tmp_path, {"box": "corrections", "title": "Corrections", "rows": [{**ROW, "status": "fixed"}]})
    assert done.returncode != 0 and "unknown keys" in done.stderr


def test_a_report_in_two_rows_stops_the_build(tmp_path: Path) -> None:
    done = render(tmp_path, patch(ROW, {"head": "Again", "text": "Same report.", "item": "5", "also": ["3"]}))
    assert done.returncode != 0 and "picked twice" in done.stderr


def test_reports_from_one_outlet_show_their_titles(tmp_path: Path) -> None:
    done = render(tmp_path, patch({**ROW, "also": ["3", "4"]}))
    assert done.returncode == 0, done.stderr
    page = (tmp_path / "out" / "index.html").read_text()
    assert ">Advisory number 3</a>" in page and ">Advisory number 4</a>" in page and ">Wire</a>" not in page
