# CLAUDE.md

This repository is public. Do not put private notes, client correspondence, or prices in it.

## What this is

A static copy of the wedding photographer site <https://www.vladotvardzik.sk>, which runs on Squarespace.
The live demo is <https://mcsdodo.github.io/tvardzik/>.

## Why it exists

It is a demo for the client, who approved it. It shows that the site can look the same without Squarespace,
and cost less. **It is not the production site.** The goal is a copy that the client cannot tell from the original.
Do not redesign it or "improve" the look unless the operator asks.

## Decisions (do not change them without the operator)

- **No photos in the repository.** All photos load from `images.squarespace-cdn.com` (decided 2026-12-04, demo only).
  Thus the demo stops to show photos if the Squarespace plan ends.
- **No Squarespace code.** The CSS and JS are our own. Only the photos come from Squarespace.
- **No Adobe font.** The original menu uses Adonis from Adobe Fonts, and its terms do not permit self-hosting.
  Mate is the free substitute. All other text uses PT Serif, the same as the original.
- **No cookie banner**, because the site sets no cookies. The Vimeo player loads only after a click.
- **`noindex` and [robots.txt](./docs/robots.txt) stay**, so that the copy does not compete with the client's site in search.
- **The contact form sends nothing**, and the lock screen of the client zone has no real password field.
  Do not copy the private client galleries.
- **Client text stays exact**, with its Slovak diacritics and typographic quotes.

## How to change it

Do not edit `docs/**/index.html`. [build.py](./build.py) overwrites these files.

1. Edit [pages](./pages), [layout.html](./layout.html), [build.py](./build.py), [site.css](./docs/assets/site.css), or [site.js](./docs/assets/site.js).
2. Run `python3 build.py`.
3. Add a line to [CHANGELOG.md](./CHANGELOG.md) if a visitor can see the change.
4. Commit the source and `docs/` together, and push to `main`. GitHub Pages publishes `docs/` in about one minute.
5. Check the deployment: `gh api repos/mcsdodo/tvardzik/pages/builds/latest --jq '.status+" "+.commit'`

To test locally, serve the site under `/tvardzik/`, because that is the base path on GitHub Pages.
Use `{root}` for internal links in `pages/`, never a link that starts with `/`.

## Things you cannot guess from the code

- **The odd numbers in the CSS are measurements** of the original (for example `.0215`, `143px`, `+ 1px`). Do not round them.
- **Type scale:** `--v` is the size in rem, and `--unit` is 1vw on desktop and 1vh on phones.
- **Blocks** have a grid area for desktop (`--d`, 24 columns) and one for phones (`--m`, 8 columns).
- **Photo grids** are placed by `layout()` in [site.js](./docs/assets/site.js). It needs the `width` and `height` attributes of each photo.
- **Album order:** the previous and next links come from the tile order in [svadby.html](./pages/svadby.html) and [galeria.html](./pages/galeria.html).
  A new album needs a page (`pages/svadby__<slug>.html`) and a tile.
- **Photo sizes:** add `?format=750w` to a photo address. The server offers 100, 300, 500, 750, 1000, 1500, and 2500.

## State on 2026-12-04

- Complete: 8 main pages, 18 albums, and the lock screen.
- Compared with the original in Chrome at 1440 and 390 px: about 1% of the pixels differ, or less.
- Not tested: Safari, and Vimeo playback.
- Not built: 32 city pages (`/svadobny-fotograf-<city>`), `/new-page`, and `/domov/vas-maly-projekt`.
- Photos from the first commits are still in the git history.

## Before a real launch

1. Copy all photos to a new host.
2. Confirm that the couples consent to the publication of their photos.
3. Build the city pages. The client needs them for search.
4. Connect the contact form to a real service.
5. Find a solution for the private client galleries. GitHub Pages cannot protect a page with a password.
6. Remove `noindex` and `robots.txt`, and add canonical addresses.
