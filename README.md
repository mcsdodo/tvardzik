# vladotvardzik.sk - static demo

A static copy of <https://www.vladotvardzik.sk>. It has no CMS, no server, no database, and no cookies.
GitHub Pages serves the [docs](./docs) folder.

## Edit the site

1. Edit a file in [pages](./pages) (content) or [layout.html](./layout.html) (header and footer).
2. Run `python3 build.py`. It needs only Python 3.
3. Commit and push. GitHub Pages publishes the change.

| Path | Content |
|---|---|
| [pages](./pages) | Page content. `__` in a file name is a `/` in the URL. |
| [layout.html](./layout.html), [build.py](./build.py) | Header, footer, menu, contact form |
| [site.css](./docs/assets/site.css), [site.js](./docs/assets/site.js) | Styles and behaviour |
| [docs/assets/img](./docs/assets/img) | Photos, WebP, two sizes each |

## Layout grid

Each block has two grid areas: `--d` for desktop (24 columns) and `--m` for phones (8 columns).

## Limits of the demo

- The photos of 17 albums load from the Squarespace image server (`images.squarespace-cdn.com`).
  Copy them before the Squarespace plan ends. The album Lívia & Dano is already in this repository.
- The contact form does not send data.
- The private client galleries are not included.
- `noindex` and [robots.txt](./docs/robots.txt) keep the copy out of search engines. Remove both before a real launch.

## Fonts

PT Serif and Mate, both under the SIL Open Font License.
The photos and texts belong to Vlado Tvardzik.
