#!/usr/bin/env python3
"""Build the static site: pages/*.html + layout.html -> docs/. Standard library only."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"

NAV = [("svadby", "Svadby"), ("galeria", "Galéria"), ("video", "Video"),
       ("klientska-zona", "Klientská zóna"), ("svadobny-fotograf", "O mne"),
       ("pre-vas", "Pre Vás"), ("kontakt", "Kontakt")]

SOCIAL = """<div class="social"><a href="https://www.instagram.com/vladotvardzik.sk/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="1.6" y="1.6" width="20.8" height="20.8" rx="5.6"/><circle cx="12" cy="12" r="4.9"/><circle cx="18" cy="6" r="1.4" fill="currentColor" stroke="none"/></svg></a><a href="https://www.facebook.com/Vladofotilasku" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.9 22.5v-9.6h3.3l.5-3.8h-3.8V6.7c0-1.1.3-1.8 1.9-1.8h2V1.5c-.3 0-1.5-.1-2.9-.1-2.9 0-4.9 1.8-4.9 5v2.8H6.7v3.8H10v9.6z"/></svg></a></div>"""

ARROW_L = '<svg class="short" viewBox="0 0 24 14"><path d="M7.9 13 2 7l5.9-6M23 7H3"/></svg><svg class="wide" viewBox="0 0 44 18"><path d="M9.9 17 2.1 9.2 9.9 1.4M2.5 9.2H43"/></svg>'
ARROW_R = '<svg class="short" viewBox="0 0 24 14"><path d="M16.1 1 22 7l-5.9 6M1 7h20"/></svg><svg class="wide" viewBox="0 0 44 18"><path d="M34.1 1.4l7.8 7.8-7.8 7.8M41.5 9.2H1"/></svg>'
ARROWS = (f'<div class="arrows"><button class="prev" aria-label="Predchádzajúce">{ARROW_L}</button>'
          f'<button class="next" aria-label="Ďalšie">{ARROW_R}</button></div>')


def field(label, control, required=True):
    req = "<small>(required)</small>" if required else ""
    return f"<label><span>{label}{req}</span>{control}</label>"


def contact_form():
    options = "".join(f"<option>{o}</option>" for o in
                      ["Google", "Instagram", "Facebook", "My wed", "Referencia", "Iné"])
    return "<form class=\"contact\" data-demo=\"form\">" + "".join([
        field("Vaše mená", '<input type="text" required>'),
        field("Email", '<input type="email" required>'),
        field("Dátum", '<input type="date" required>'),
        field("Miesto svadobného obradu", '<input type="text" required>'),
        field("Miesto svadobnej hostiny", '<input type="text" required>'),
        field("Približný počet hostí", '<input type="text">', False),
        field("Ako ste sa o mne dozvedeli?",
              f'<select><option value="">Vyberte jednu z možností</option>{options}</select>', False),
        field("Správa", "<textarea required></textarea>"),
    ]) + '<button class="btn" type="submit">Odoslať formulár</button></form>'


def album_links(path, root):
    """Previous and next album, in the order of the tiles on the parent page."""
    parent = ROOT / "pages" / (path.split("/")[0] + ".html")
    if "/" not in path or not parent.exists():
        return ""
    tiles = re.findall(r'<a href="\{root\}([^"]+)/">.*?<h3>(.*?)</h3>', parent.read_text(encoding="utf-8"))
    order = [href for href, _ in tiles]
    if path not in order:
        return ""
    i = order.index(path)
    out = ""
    if i > 0:
        out += (f'<a class="prev-album" href="{root}{tiles[i - 1][0]}/"><svg viewBox="0 0 9 16"><path d="M7.3 14.7 2.5 8l4.8-6.8"/></svg>'
                f'<span>{tiles[i - 1][1]}</span></a>')
    if i < len(tiles) - 1:
        out += (f'<a class="next-album" href="{root}{tiles[i + 1][0]}/"><span>{tiles[i + 1][1]}</span>'
                '<svg viewBox="0 0 9 16"><path d="M1.6 1.2 6.5 8l-4.9 6.7"/></svg></a>')
    return f'<nav class="albums-nav">{out}</nav>\n'


def build():
    layout = (ROOT / "layout.html").read_text(encoding="utf-8")
    for src in sorted((ROOT / "pages").glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        meta, body = re.match(r"<!--\n(.*?)\n-->\n(.*)", raw, re.S).groups()
        meta = dict(line.split(": ", 1) for line in meta.splitlines() if ": " in line)
        path = "" if src.stem == "index" else src.stem.replace("__", "/")
        root = "../" * (path.count("/") + 1) if path else ""
        nav = "".join(
            f'<a href="{root}{slug}/"{" class=on" if path.split("/")[0] == slug else ""}>{label}</a>'
            for slug, label in NAV)
        page = layout if meta.get("layout") != "none" else "{content}"
        for key, value in {
            "content": body + album_links(path, root), "nav": nav, "form": contact_form(), "arrows": ARROWS, "social": SOCIAL,
            "title": html.escape(meta["title"]), "description": html.escape(meta.get("description", "")),
            "home": root or "./", "root": root,
        }.items():
            page = page.replace("{" + key + "}", value)
        target = DOCS / path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")
        print(target.relative_to(ROOT))


if __name__ == "__main__":
    build()
