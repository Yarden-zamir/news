---
name: newspaper
description: Edit, build or publish a Gazette-style static newspaper from Riffle profiles or other news items. Use for a news page, a digest site, a newspaper edition or the weekly issue. A feed summary in chat needs no site.
license: MIT
---

# Newspaper

Make one issue with a ranked front page for each edition. Keep the Gazette's neo-brutalist design, source notes, archive and history across issues.

## Choose the work

- For an editorial review or proposal, return the findings or draft. For a preview, build in an isolated local site with the relevant history. Leave shared files and publication alone.
- For an existing paper, read its instructions, last issue and site configuration. Apply the weekly schedule only to the scheduled job or an equivalent request. Respect its profile order, window, recurring columns and delivery scope.
- For a new paper, use a Git site folder. Keep raw input and the deny list out of Git. Serve only `public/`. A private issue exposes read marks and saved items. Keep it in a separate, access-controlled output tree. The audience field supplies no access control.

Set `SKILL` to this folder, `SITE` to the site root and `DATE` to the issue date (local `YYYY-MM-DD`, today for a fresh issue). Set `DESK="$SITE/desk/$DATE"` and `ISSUES="$SITE/public/issues"`. Check for an existing issue before writing. Preserve the original inputs and date on a rebuild. Create missing directories for a new issue.

Run each helper as `uv run --no-project --python 3.12 "$SKILL/<script>" <arguments>`. Use a clean environment with no extra import paths. Commands below abbreviate that prefix.

## Collect and edit

1. For Riffle, follow [account and profile setup](references/riffle.md). One opted-in profile makes one edition. Fetch in edition order with [riffle_items.py](riffle_items.py) `"$DESK/items.json" --profiles "$PROFILES" --days "$DAYS"`. For other sources, write the [items file](references/issue.md) directly.
2. Review the whole input for the intended audience. Unpicked items can appear in **In brief** or **Also shipped**. The collector also includes existing share links. Keep only links approved for these readers. Never expose private feed data in public output.
3. Read `$ISSUES/*/covered.json` and each candidate's full text in the item or original page. Check every claim, date and number. Quote verbatim. Write [picks](references/issue.md) to `$DESK/picks.json`. For tone and box placement, consult [example-picks.json](example-picks.json). Write fresh copy.

### Editorial rules

- Lead with the most interesting story for this reader. Rank the rest in reading order. Put each item in one place. Combine distinct sources for one story with `also`. Pick only one item per URL.
- Exclude items from earlier issues. History matches normalized URLs and, for articles, matching titles within 36 hours. For a development, pick a genuinely new item. Put the earlier item's URL from history in `follows`. Say what changed in the deck.
- Write one or two sentences per deck, at most 25 words total. Add information beyond the headline. Explain unfamiliar names for public readers. Keep facts plain. Save fresh jokes for banners, box titles, notes, classifieds and blotter charges.
- With fewer than eight items in a section, use a lead and side stories with `flow: []`. Use status items only in a weather box. Leave routine releases to the ticker. Add links through picks so each story link carries the source and original headline.

### Security desk

When the paper has a security profile, it becomes its own edition, after the others. Vulnerabilities, breaches and exploits go there, so they never crowd the other editions.

- Readers run the projects in the desk's release sources, plus their platforms and self-hosted apps, such as macOS, iOS, Linux, OpenSSH, git, Node.js, Python and Docker. Leave out flaws in products they do not run, such as enterprise appliances.
- Sort each vulnerability into one tier, and give each tier a [patch box](references/issue.md#press-boxes) in that order:
  - **Patch now**: readers run it, and it is exploited, has a public exploit, or runs code without a login.
  - **Patch this week**: readers run it and a fix exists, with no known attacks.
  - **Know about**: breaches, incidents and research that need no action from readers.
- Give one vulnerability one row. Put its primary advisory in `item` and other reports of the same CVE or incident in `also`. Say what an attacker gets in `text`, the fixed versions or the workaround in `fix`, and the status.
- Give cards only to the edition's lead and at most two side stories: the worst Patch now item, or an incident whose story matters beyond its patch.
- Attacks on how developers work, such as poisoned agent instructions or fake fixes in issue trackers, are dev stories. Put at most one security story on the front of the dev edition.
- Add a `numbers` entry that counts the Patch now rows and links to `#security`.
- A security item from another section, such as one from a general news source, moves to the security edition. Put outside stories about vulnerabilities in the `security` section.

### Follow sources

For outside stories, record the real URL, publication time and `bonus: true`. Give every displayed bonus item exactly one [checked Riffle source](references/riffle.md#follow-sources). Discovery and preview need write access even though they save nothing. Skip optional extras if the check is unavailable. If required coverage is blocked, keep the issue in draft and report the gap.

### Spotlight

For a recurring full-width band, follow the [spotlight rules](references/issue.md#spotlight). Quote every new item from that source in the edition. Check any band follow source too.

### Images

Aim for one image per six cards. Run [page_images.py](page_images.py) `"<article URL>"` for each candidate. Inspect the images. Prefer an in-article photo, chart, screenshot or diagram that tells the story. Reject logos, headline cards and house illustrations. Give the lead a relevant image from its article when possible. Otherwise use text alone. Link the publisher's HTTPS image and describe it in `alt`. The renderer credits it. Never copy it into the site.

## Build

Use [gazette.py](gazette.py) for both steps. Supply the site's HTTPS origin, title and one-sentence description. Include `--deny` when a deny list applies. Omit the option for a paper without one. If an expected list or history is missing, recover it before release.

```sh
gazette.py render "$DESK/items.json" "$DESK/picks.json" "$ISSUES/$DATE/index.html" \
  --history "$ISSUES" --deny "$SITE/deny.txt"
gazette.py site "$SITE/public" --site "$ORIGIN" --title "$TITLE" --description "$DESCRIPTION"
```

Check the reported number of earlier issues. Fix rejected inputs and repeat the affected steps. Keep generated HTML and `covered.json` intact. The site build uses the manifests for the home page, archive, feed, sitemap and navigation. It also writes the 404 page and copies the licensed fonts from `assets/fonts/`.

## Check

[Inspect the rendered issue](references/check.md) at desktop and phone widths, in light and dark modes. Check every edition, column balance, story notes and archive order. Adjust picks and rebuild until the pages pass. Check the working tree before delivery. Investigate any unexpected edit or deletion of an earlier issue.

## Reader sync

When `items.json` includes `home`, readers can sign in and mark their own items. [Check the reader controls and server prerequisites](references/riffle.md#reader-sync) when setting up or troubleshooting sync.

## Publish

For a publication request, follow the site's [delivery and live checks](references/check.md#publish). On the managed Gazette, a push to the deployment branch publishes the committed site through kitshn. Never deploy it with Wrangler. Report what readers can reach and any checks that remain unresolved.
