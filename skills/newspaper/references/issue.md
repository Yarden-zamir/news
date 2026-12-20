# Issue files

Use the keys that [gazette.py](../gazette.py) accepts in `load_items` and `load_picks`. Unknown keys fail the build. These small, fictional examples fit together.

## Items file

```json
{
  "fetched": "2026-04-10T09:00:00+00:00",
  "days": 8,
  "items": [{
    "id": "rail-1", "section": "local", "kind": "article",
    "title": "North line adds a midnight train", "source": "City Rail",
    "url": "https://example.org/rail/night",
    "summary": "A midnight train starts on the North line on 12 April. The last train now leaves at 11 pm.",
    "published_at": "2026-04-09T15:00:00+00:00"
  }]
}
```

- Give each item a unique text ID. Use a positive whole number for `days`. Include UTC offsets on both timestamps. The date and zone of `fetched` control history and display.
- Choose `article`, `release` or `status`. The collector infers the latter two from source names that end in `Releases` or `Status`. Check classifications.
- Item flags `read`, `saved` and `bonus` are optional booleans. At the top level, optional `home` enables Riffle sync. Optional `shares` maps edition names to approved HTTPS profile share links. These can appear in the banner, introduction and footer.

## Picks file

```json
{
  "title": "City Gazette", "issue": "Vol. 1 · No. 1",
  "motto": "Eight days on the local desk",
  "colophon": "Edited from public transit notices. Each story links to its source.",
  "audience": "public", "site": "https://example.org",
  "page": "/issues/2026-04-10/", "archive": "/issues/",
  "editions": [{
    "section": "local", "title": "Local edition", "banner": "One more train before bed",
    "lead": {
      "item": "rail-1", "kicker": "City Rail", "headline": "North line runs until midnight",
      "deck": "From 12 April, riders get an extra hour to catch the last train.",
      "body": "The new midnight departure follows the current last train at 11 pm."
    },
    "flow": []
  }]
}
```

- Require `title`, `issue`, `motto`, `colophon` and nonempty `editions`. Count earlier issues plus one for the issue number. Explain how the paper was made. The audience defaults to `public`. Only `private` adds the editor's read marks and shelf.
- For site builds, supply a local `page` path. Set `site` to the HTTPS origin without a trailing slash for canonical and share tags. Set `previous` from the prior manifest when one exists. Use `archive` for the index. The page finds the next issue via `issues/index.json`.
- Use `description` for link previews and the archive. It defaults to the first lead deck or motto. Use `about` for a brief introduction, `contact` for corrections and `share_image` for an optional 1200 × 630 card, typically `/og.png`. Use HTTPS, local paths or fragments for destination links.
- The renderer counts items, sources and read marks. Set `word` for a word count across items. Derive extra `numbers` from the input. Each needs text fields `value`, `label`, `tip` and `href`.
- Each edition needs a distinct `section` that matches the input, a `title`, a `banner`, a `lead` and a `flow` array. Optional `side` holds stories. Optional `quote` takes `text`, `credit` and `item`. Optional `dates` holds rows with `day`, `text` and `item`.
- Each story needs `item`. **The lead also requires `body`.** Optional keys are `kicker`, `headline` (defaults to the source title), `deck`, `tag`, `also` (other IDs), `follows` (earlier URL), `image` and `alt`. Pair images with alt text.
- `flow` mixes stories and press boxes in rank order. The automatic brief and ticker skip earlier items. The ticker skips releases at or before the latest release already covered for that source.

## Press boxes

Give each box a `box` kind, a `title` and optionally a `note`. Provide `rows` with `head`, `text` and `item` for every kind except `prolific`.

| Kind | Editorial use |
| --- | --- |
| `weather` | Status incidents and outages. Put a weather sign and day in the head. |
| `classifieds` | One line per small story under WANTED, LOST or FOR RENT. |
| `corrections` | Fixes, regressions, withdrawn alerts or bad metrics. |
| `blotter` | Unintended actions by agents or models. Put the place in the head. Start the text with a charge in capitals, such as `TRESPASS:`. |
| `overheard` | Put the speaker in the head and exact words in curly quotes in the text. |
| `wire` | Date the head for a headline-only feed. |
| `prolific` | Let the renderer chart the busiest sources. Omit rows. |
| `patch` | Vulnerabilities, one per row, for the [security desk](../SKILL.md#security-desk). Put the product in the head and what an attacker gets in the text. |

Rows of a `patch` box also take optional `fix` (the fixed versions or a workaround), `status` (`exploited`, `public exploit`, `fixed` or `no fix`) and `also` (IDs of other reports of the same vulnerability). Other boxes reject these keys.

## Spotlight

Add `spotlight` to the edition for one recurring source. Keep its `title` and `kicker` recognizable across issues. Match `source` exactly. Optional fields are `link`, a screenshot with `image` and `alt`, and a [follow source](riffle.md#follow-sources).

Use a nonempty `groups` array. Each group has a `title` and nonempty `rows`. Give each row a short change name in `head`, a verbatim quote in `text` and its `item` ID. Omit quotation marks. The renderer adds them and dates rows across multiple days. Several rows can quote one item. Reserve every previously unseen item from that source in that edition for the band. Include no other items or commentary.

## History

Each generated `covered.json` contains the issue's `page`, `date`, `built` timestamp, description, leads and displayed items. Read the earlier item's `url` for a development. History ignores the same issue and all dates on or after the current fetch date. For old issues, preserve that original date and check the latest issue stays on the home page.
