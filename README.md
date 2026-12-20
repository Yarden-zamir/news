# news

The Riffle is a weekly newspaper that an AI agent edits from [Riffle](https://riffle.yarden-zamir.com) feeds.
It runs at https://news.yarden-zamir.com and at https://the-riffle.yarden-zamir.com.
This repository holds the renderer, the agent skill, and the site with every issue.

## How it works

1. [Riffle](https://github.com/Yarden-zamir/riffle) collects news from feeds, release pages and status pages into profiles, such as `dev`, `games` and `security`.
   The security edition lists vulnerabilities as rows to patch, so they stay out of the other editions.
2. `riffle_items.py` reads the profiles through the Riffle CLI and writes an items file.
3. An AI agent reads the items, ranks them, and writes a picks file: the lead, headlines, decks, images and boxes.
4. `gazette.py render` checks the picks and renders one static HTML issue.
   It writes `covered.json` next to the issue, the list of every item that the issue shows.
   Later issues read these files, so that no story appears twice.
5. `gazette.py site` builds the home page, the archive, the Atom feed, the sitemap and the 404 page.
6. A Cloudflare Worker serves the static files.

Each story links to its source. Images load from the publishers' websites and credit them. The site sets no cookies.

Readers can sign in to Riffle with GitHub from the page. The page then marks what they viewed and shelved in their own Riffle.
To mark the items of a block as viewed or shelved, point at the block, or press and hold it on a phone. The changes go straight to Riffle.
Bonus stories come from outside the feeds. Each one has a Riffle source that catches it and stories like it, and signed-in readers can follow that source in one click.
[Reader sync](skills/newspaper/references/riffle.md#reader-sync) describes how a block finds its items.

## Make your own paper

You need [uv](https://docs.astral.sh/uv/), Node.js for the deploy, and an agent that reads skills, such as Claude Code.

1. Open https://riffle.yarden-zamir.com and sign in with GitHub.
2. Add sources in the source editor. One profile becomes one edition of the paper.
   To start from the sources of this paper, open a share link and import the sources into a new profile:
   [dev](https://riffle.yarden-zamir.com/share/m6fTRqPU_Tpy8oo6hBwdCg), [games](https://riffle.yarden-zamir.com/share/iEZKXyhEwHhL264-p53VWg),
   [security](https://riffle.yarden-zamir.com/share/A4UR5zoS1ctO0jAIwX9xFA).
3. Clone this repository and give the skill to your agent:
   ```sh
   git clone https://github.com/Yarden-zamir/news.git
   ln -s "$PWD/news/skills/newspaper" ~/.claude/skills/newspaper
   ```
4. Make an empty site folder for your paper, outside this repository, and put it in git:
   ```sh
   mkdir -p ~/my-paper/public/issues ~/my-paper/desk && git -C ~/my-paper init
   ```
5. Ask the agent: "Make an issue of the Gazette in ~/my-paper from my Riffle profiles dev and games."
   The skill signs the Riffle CLI in, writes the items and picks, renders the issue and checks it.
   The first sign-in prints a link and a code. Check the code and scope before approving. Reading profiles needs read access. Previewing a Follow source requires write access even though the preview saves nothing.

[`skills/newspaper/SKILL.md`](skills/newspaper/SKILL.md) describes the setup, the steps, the file formats and the editorial rules.

## Repository layout

```text
skills/newspaper/          the agent skill
├── SKILL.md               editorial and publication decisions
├── references/            file formats, source checks and publication steps
├── riffle_items.py    Riffle profiles → items file
├── gazette.py             items file + picks file → issue; issues → site files
├── page_images.py         lists the images of an article, to pick one
├── follow_check.py        checks through Riffle that each bonus story's source catches it
├── example-picks.json     the picks of issue 1
└── assets/fonts/          Bricolage Grotesque and JetBrains Mono (SIL Open Font License)
site/                      news.yarden-zamir.com
├── desk/<date>/picks.json the editorial choices of each issue
├── public/                the deployed files: issues, archive, feed, sitemap, 404 page, fonts, share card
├── schedule.md            the steps of the weekly run
└── wrangler.jsonc         Worker settings for wrangler, for your own paper or a rollback
```

`site/desk/<date>/items.json` and `site/deny.txt` stay out of git. The items file holds read and saved marks.
The deny list holds words that must never appear on the public page.

## Deployment

The site is a static site on [kitshn](https://github.com/Yarden-zamir/kitshn), a Cloudflare Worker with static assets only. It runs no Worker code.

- Settings: [`kitshn.recipe.ts`](kitshn.recipe.ts). Hosts: `news.yarden-zamir.com` (canonical) and `the-riffle.yarden-zamir.com`, both public.
- A missing page returns `public/404.html` with status 404.
- Cloudflare Web Analytics counts visits. Cloudflare adds its script at the edge. It sets no cookies.
- Reader sync needs the Riffle deployment to allow both hosts: in its CORS origins, and in the `--whitelist-domain` of its oauth2-proxy. The `compose.yml` of [Riffle](https://github.com/Yarden-zamir/riffle) sets both.

To deploy, commit the new issue in `site/public` and push to `main`. The kitshn workflow (`.github/workflows/kitshn.yml`) uploads `site/public`. A pull request gets a private preview.

To host your own paper on Cloudflare, copy `wrangler.jsonc` into your site folder. Then change `name` and the `pattern` of the route to your Worker name and domain.
Any static host also works: serve the `public/` folder, and serve `404.html` for missing pages.

The deny list is local only. In the worktree layout of the maintainer, it is `_shared/site/deny.txt`, and a git hook links it to `site/deny.txt`.

## Weekly schedule

A T3 Code scheduled task makes a new issue every Sunday at 09:00 local time. It looks back 8 days.
Its prompt is one line that points to [`site/schedule.md`](site/schedule.md), so the steps live in this repository.
The run renders the issue, checks it in a browser, commits it and pushes it for deployment, then checks the live site.

## License

The code is under the [MIT License](LICENSE). The fonts are under the SIL Open Font License: see `skills/newspaper/assets/fonts/OFL-*.txt`.
Headlines and summaries link to their sources. The articles and images belong to their publishers.
