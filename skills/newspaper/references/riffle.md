# Riffle for a newspaper

## Account and profile setup

Use the `riffle` skill when available. For a standalone installation, use the CLI package spec from `CLI_SPEC` in [riffle_items.py](../riffle_items.py). Use the configured `RIFFLE_CLI` override if present. Below, `riffle` means `uvx --from "$RIFFLE_CLI" riffle` with that spec. Keep the default origin or set `RIFFLE_SERVER` consistently for another server.

1. Run `riffle auth status`. Reuse valid access to the right account. Collection only needs read access. Check if the requested issue requires discovery, follow previews or new share links. Those POST requests require write access.
2. If login is needed, start `riffle auth login --name "newspaper on <machine>"` in the background. Add `--write` only for operations that need it. Give the user the approval link and comparison code privately. Ask them to sign in with GitHub, compare code and access, then approve. The command waits up to ten minutes. Check its exit and status before continuing. Never print or copy CLI credentials.
3. Read `riffle api /profiles`. Set `PROFILES` to the comma-separated names approved for the paper, in edition order. Set `DAYS` from the brief, typically eight for a weekly issue. If setup is part of the request, group sources by profile in the source editor or import a shared set into a new profile.
4. Inspect the collector's `shares` map before rendering. Anyone with a share link can view and import the enabled sources. Keep unapproved links out of the render input, even for existing shares. To create or reuse an authorized link, use `riffle api -X POST /shares -d '{"profile":"<name>"}'` before collection. To revoke a link on request, use `DELETE /shares/<token>`. Omission from the paper leaves the original share intact.

## Follow sources

A profile share offers a collection. A Follow button offers a source that catches one or more bonus stories or a spotlight's items. A working button needs the Riffle `home` field and reader sync.

Add a top-level `follow` array to the picks. A sample entry follows.

```json
{
  "name": "City news · transit",
  "plugin": "rss-atom",
  "config": {"url": "https://example.org/feed.xml", "include_any": ["train", "bus"]},
  "items": ["bonus-1", "bonus-2"]
}
```

- List only displayed bonus IDs. A spotlight's own `follow` is one object without `items`. Its rows supply the IDs, including any bonus items. Never assign an ID twice. Leave `profile` out of the public config. Readers choose their own.
- Reuse the same plugin, URL and terms for the same publication and topic across issues. For discovery, use `riffle api -X POST /sources/discover -d '{"url":"<story or site URL>"}'`.
- Use the whole publication if it fits the paper. Otherwise choose `include_any` terms for both this story and related coverage. Name the source by publication and topic. Without a feed, consider `html-news` on a listing page with `article_path_prefix`, or a `news-sitemap` found via discovery.
- When there are follow sources, run [follow_check.py](../follow_check.py) `"$DESK/items.json" "$DESK/picks.json"`. Use `--riffle "<CLI command>"` for a custom CLI. It posts previews without subscribing. Inspect the titles. A sample covers at most ten items from 30 days. `caught` confirms the URL. `fits` indicates compatible rules and sample coverage.
- Fix each failed preview and `MISSED` source. For every `UNSURE`, check the feed's section directly, even on a successful exit. Correct the source and recheck. If no plugin fits, omit an optional story from the input or report the required gap. Only change Riffle when the task authorizes that separate work. In that case, follow its review process and recheck after deployment.

## Reader sync

The paper stores no account data or cookies for sync. Riffle handles `/auth/start?rd=<page>` and `/auth/sign_out?rd=<page>`. Check each site origin in `RIFFLE_CORS_ORIGINS` and each return host in oauth2-proxy's `--whitelist-domain`. The site and Riffle need a shared registrable domain for the `SameSite=Lax` session cookie. A failed initial connection can leave the bar hidden.

- The page matches each block's `data-entries` URLs against the reader's `/changes` window. IDs vary by account. Viewed and Shelved affect every matched item in that block. Dismissed links fade, saved links get a highlight and a block fades when all matched items are dismissed. Marks preserve layout.
- Check hover, keyboard focus and the long-press sheet on touch. Blocks without items get no actions. Follow can appear even without a matching feed item. Check an existing matching source links back to Riffle.
- Only exercise writes with an authorized account and scope. Follow creates a new profile if selected, adds the source and requests a refresh. Verify the result on Riffle. State reloads on tab return and every minute while visible outside writes.
