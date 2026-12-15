# Check the rendered paper

Use the project’s approved rendering checks. Use T3 preview tools only for requested browser work. If the user requests a local browser preview and no preview exists, serve only the output folder on loopback.

```sh
uv run --no-project -m http.server "$PORT" --bind 127.0.0.1 --directory "$SITE/public"
```

Use an available port and open `http://127.0.0.1:<port>/`. For an older issue, also open its dated path. Keep a detached preview available when the user requested one. Close temporary checks when finished.

1. Inspect the front and the end of every edition. Try the edition selector and follow representative source notes and development links. Check the dated page and the home page. Scroll to lazy images before assessing them. Offscreen images can stay unloaded in a hidden tab.
2. Compare lead and side heights. Check the packed column totals in each visible edition. This browser expression gives measurements when page evaluation is available.

   ```js
   [...document.querySelectorAll(".edition")].map(ed => [
     ed.dataset.section,
     [...ed.querySelectorAll(".flow.packed > .col")].map(col =>
       [...col.children].reduce((sum, child) => sum + child.scrollHeight, 0)),
     ed.querySelector(".lead").offsetHeight,
     ed.querySelector(".side")?.scrollHeight
   ])
   ```

3. Inspect the actual gaps. Rework one-line boxes and columns that end far above the others. If the side overwhelms the lead, move a story or quote into the flow where the section size permits. Rebuild the issue and site after edits.
4. Inspect light and dark modes and a phone width around 390px. Check for horizontal scrolling. Restore the system appearance and original width.
5. Check `/issues/` lists the newest issue first. Verify the page, archive, `issues/index.json`, feed and sitemap agree. Check the generated HTML and manifest for private details, including share links and automatically selected items.

## Publish

Check `git status` and inspect the diff. Limit the new issue changes to `desk/<date>/picks.json`, `public/issues/<date>/` and the generated site files. Stop if an earlier issue changed unexpectedly. Keep raw `items.json`, `deny.txt` and private outputs out of the published tree and commits.

- For the managed Gazette, check the repository README, deployment workflow and `kitshn.recipe.ts`. Verify the actual output and hosts there if an older README names a different file. A pull request gets a private preview. For authorized publication, commit the reviewed files and follow the repository's integration process. The push to `main` deploys committed `site/public` through kitshn. Never use Wrangler for this deployment.
- For another paper, follow its host's documented process. Serve only `public/` and return `404.html` with status 404 for missing pages.

Verify the deployment result separately from the repository update. Check the canonical home page and each configured alias for the expected issue number and date. Open the dated issue and check `/issues/`, `/feed.xml` and `/sitemap.xml` list it. Request a nonexistent path and verify HTTP 404. If a check fails, distinguish a failed deploy from a stale page before retrying. Report the last verified result and what remains unknown.
