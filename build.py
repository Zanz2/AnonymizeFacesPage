#!/usr/bin/env python3
"""Builds the Anonymize Faces website (GitHub Pages). Standard library only.

  python3 build.py    writes index.html, privacy_policy.html and terms_of_service.html, plus one folder per language

Edit i18n/<lang>.json (home page) and legal/<lang>/*.md (policy and terms, shown word for word), never the generated HTML.
The App Store listing and the app link to /privacy_policy and /terms_of_service (also under /de/ etc.): keep those names.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://zanz2.github.io/AnonymizeFacesPage"
CONTACT_EMAIL = "garazraz@outlook.com"
APP_ID = "6799607670"
APP_STORE_URL = f"https://apps.apple.com/app/id{APP_ID}"
NAME = "Anonymize Faces"
LANGS = ["en", "de", "es", "fr", "zh", "ko", "ja"]  # first is the default, served at the site root
LEGAL = ["privacy_policy", "terms_of_service"]

ICONS = {
    "sparkle": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "grid": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M9.3 4v16M14.7 4v16M4 9.3h16M4 14.7h16"/>',
    "draw": '<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2"/><path d="M12 8.5v7M8.5 12h7"/>',
    "video": '<rect x="3" y="6.5" width="12.5" height="11" rx="2.4"/><path d="M15.5 11l5-3v8l-5-3"/>',
    "pin": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="9.5" rx="2.2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
    "check": '<path d="M5 12.5l4.2 4.2L19 7"/>',
    "shield": '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.3-7.5 9.5-4.3-1.2-7.5-4.9-7.5-9.5V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.6 3.5 5.4 3.5 8.5s-1.1 5.9-3.5 8.5c-2.4-2.6-3.5-5.4-3.5-8.5s1.1-5.9 3.5-8.5z"/>',
    "mail": '<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="M4 7l8 6 8-6"/>',
    "arrows": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4"/>',
}
C: dict[str, dict] = {}


def icon(name: str, cls: str = "") -> str:
    attr = f' class="{cls}"' if cls else ""
    return (f'<svg{attr} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def shape(value):
    if isinstance(value, dict):
        return {k: shape(v) for k, v in value.items() if k != "subtitles"}  # some languages have an extra note there
    return [shape(v) for v in value] if isinstance(value, list) else "."


def up(lang: str) -> str:
    return "" if lang == LANGS[0] else "../"


def link(lang: str, to_lang: str, page: str) -> str:
    """Relative link; .html also works from disk and with a plain local server."""
    folder = "" if to_lang == lang else up(lang) + ("" if to_lang == LANGS[0] else f"{to_lang}/")
    return f"{folder}{'index' if page == 'home' else page}.html"


def public_url(lang: str, page: str) -> str:
    return f'{SITE_URL}/{"" if lang == LANGS[0] else lang + "/"}{"" if page == "home" else page}'


def mailto(c: dict) -> str:
    return f"mailto:{CONTACT_EMAIL}?subject={quote(c['support']['mail_subject'])}"


def langs_html(lang: str, page: str) -> str:
    return "".join(
        f'<a href="{link(lang, l, page)}" hreflang="{C[l]["html"]}" lang="{C[l]["html"]}"'
        + (' aria-current="true"' if l == lang else "") + f'>{esc(C[l]["label"])}</a>' for l in LANGS)


def top(c: dict, lang: str, page: str, title: str, description: str) -> str:
    a = up(lang) + "assets/"
    home = "" if page == "home" else "index.html"
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{C[l]["html"]}" href="{public_url(l, page)}">' for l in LANGS)
    return f"""<!doctype html>
<html lang="{c['html']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#f4f9fa" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#071316" media="(prefers-color-scheme: dark)">
  <meta name="apple-itunes-app" content="app-id={APP_ID}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{public_url(lang, page)}">
  <meta property="og:image" content="{SITE_URL}/assets/icon-512.png">
  <link rel="canonical" href="{public_url(lang, page)}">
{alternates}
  <link rel="alternate" hreflang="x-default" href="{public_url(LANGS[0], page)}">
  <link rel="icon" type="image/png" href="{a}favicon.png">
  <link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
  <link rel="stylesheet" href="{a}site.css">
  <script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">{esc(c['skip'])}</a>
<header class="nav">
  <div class="wrap nav-inner">
    <a class="brand" href="index.html"><img src="{a}icon-512.png" alt="" width="30" height="30"><span>{NAME}</span></a>
    <nav class="nav-links" aria-label="{esc(c['main'])}">
      <a href="{home}#features">{esc(c['features'])}</a>
      <a href="{home}#styles">{esc(c['styles'])}</a>
      <a href="{home}#pro">{esc(c['pro'])}</a>
      <a href="{home}#faq">{esc(c['faq'])}</a>
    </nav>
    <div class="nav-end">
      <details class="lang"><summary aria-label="{esc(c['language'])}">{icon('globe')}<span>{esc(c['label'])}</span></summary><div class="lang-menu">{langs_html(lang, page)}</div></details>
      <a class="btn btn-primary btn-small" href="{esc(mailto(c))}">{esc(c['support']['contact_button'])}</a>
    </div>
  </div>
</header>
"""


def bottom(c: dict, lang: str, page: str) -> str:
    a, s = up(lang) + "assets/", c["support"]
    home = "" if page == "home" else "index.html"
    return f"""<footer class="site">
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand" href="index.html"><img src="{a}icon-512.png" alt="" width="30" height="30"><span>{NAME}</span></a>
        <p>{esc(c['tagline'])}</p>
      </div>
      <nav aria-label="{esc(c['footer'])}">
        <a href="{home}#faq">{esc(c['faq'])}</a>
        <a href="privacy_policy.html">{esc(s['privacy'])}</a>
        <a href="terms_of_service.html">{esc(s['terms'])}</a>
        <a href="{esc(mailto(c))}">{esc(s['contact_button'])}</a>
      </nav>
    </div>
    <div class="foot-langs" aria-label="{esc(c['language'])}">{langs_html(lang, page)}</div>
    <p style="margin-top:20px">{esc(s['copyright'])}</p>
  </div>
</footer>
<script src="{a}site.js" defer></script>
</body>
</html>
"""


def home_page(c: dict, lang: str) -> str:
    a, s, app = up(lang) + "assets/", c["support"], c["app"]
    checks = lambda items, name="check": "".join(f"<li>{icon(name)}<span>{esc(x)}</span></li>" for x in items)
    cards = "".join(
        f'<article class="card reveal{" wide" if i < 2 else " full" if i == 5 else ""}"><div class="ic">{icon(ic)}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></article>'
        for i, (ic, t, d) in enumerate(c["cards"]))
    styles = "".join(
        f'<figure class="look reveal"><img src="{a}{img}.webp" alt="" loading="lazy" width="800" height="800" style="object-position:{pos}"><figcaption>{esc(label)}</figcaption></figure>'
        for (img, pos), label in zip([("style-mosaic", "0% 40%"), ("style-blur", "50% 60%"), ("style-eyes", "50% 60%"), ("after", "60% 40%")], c["styles_labels"]))
    steps = "".join(f'<div class="step reveal"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in c["steps"])
    link_fix = lambda t: re.sub(r'href="(privacy_policy|terms_of_service)"', r'href="\1.html"', t)
    faq = [c["newfaq"][0], *s["faq"], *c["newfaq"][1:]]
    qa = "".join(f'<details class="reveal"><summary>{esc(q)}</summary><div class="a"><p>{link_fix(x)}</p></div></details>' for q, x in faq)
    note = "".join(f'<p class="faq-note">{esc(x)}</p>' for x in s["subtitles"][1:])
    first, second = c["headline"]
    return top(c, lang, "home", f"{NAME} — {first} {second}" if lang not in ("zh", "ja") else f"{NAME} — {first}{second}", c["desc"]) + f"""
<main id="main">
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <span class="eyebrow"><b>{esc(c['tag'])}</b>{esc(c['eyebrow'])}</span>
        <h1>{esc(first)}<br><span class="grad-text">{esc(second)}</span></h1>
        <p class="lead">{esc(c['lead'])}</p>
        <div class="hero-cta">
          <a class="btn btn-primary btn-large" href="{APP_STORE_URL}">{esc(c['store'])}</a>
          <a class="btn btn-ghost btn-large" href="#how">{esc(c['how'])}</a>
        </div>
        <ul class="trust">{checks(c['trust'])}</ul>
      </div>
      <div class="stage">
        <div class="phone">
          <div class="screen">
            <div class="island"></div>
            <div class="status" aria-hidden="true"><span>9:41</span><i></i></div>
            <div class="app-title" aria-hidden="true">{NAME}</div>
            <p class="app-hint" aria-hidden="true">{esc(app['hint'])}</p>
            <div class="ba">
              <img src="{a}after.webp" alt="" width="1000" height="1000" draggable="false">
              <img class="ba-before" src="{a}before.webp" alt="" width="1000" height="1000" draggable="false">
              <span class="pill pill-l">{esc(app['original'])}</span><span class="pill pill-r">{esc(app['result'])}</span>
              <span class="ba-line"><i>{icon('arrows')}</i></span>
              <input type="range" min="0" max="100" value="50" aria-label="{esc(c['slider'])}">
            </div>
            <p class="app-caution">{esc(app['caution'])}</p>
            <div class="app-bar" aria-hidden="true"><b>{esc(app['save'])}</b><span>{esc(app['over'])}</span></div>
          </div>
        </div>
        <div class="chip chip-b" aria-hidden="true"><span class="dot">{icon('lock')}</span><span>{esc(c['chipb'])}<small>{esc(c['chipbs'])}</small></span></div>
      </div>
    </div>
  </section>

  <section id="features">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{esc(c['fk'])}</span><h2>{esc(c['ft'])}</h2><p>{esc(c['fs'])}</p></div>
      <div class="bento">{cards}</div>
    </div>
  </section>

  <section id="styles" style="padding-top:0">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{esc(c['styles'])}</span><h2>{c['gt']}</h2><p>{esc(c['gs'])}</p></div>
      <div class="looks">{styles}</div>
    </div>
  </section>

  <section id="how" style="padding-top:0">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{esc(c['sk'])}</span><h2>{esc(c['st'])}</h2></div>
      <div class="steps">{steps}</div>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="band-inner reveal">
        <div>
          <span class="kicker" style="color:#8fdbe2">{esc(c['bk'])}</span>
          <h2>{esc(c['bt'])}</h2>
          <p>{esc(c['bx'])}</p>
          <a href="privacy_policy.html">{esc(c['bl'])} →</a>
        </div>
        <ul class="band-points">{checks(c['points'], 'shield')}</ul>
        {icon('shield', 'shield-art')}
      </div>
    </div>
  </section>

  <section id="pro">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{esc(c['pk'])}</span><h2>{esc(c['pt'])}</h2><p>{esc(c['ps'])}</p></div>
      <div class="plans plans-2">
        <article class="plan reveal"><h3>{NAME}</h3><div class="price">{esc(c['free'])}</div><p class="desc">{esc(c['freed'])}</p><ul>{checks(c['freel'])}</ul></article>
        <article class="plan reveal featured"><h3>{NAME} Pro</h3><div class="price">{esc(c['prod'])}</div><p class="desc">{esc(c['prop'])}</p><ul>{checks(c['prol'])}</ul></article>
      </div>
      <p class="fine">{esc(c['note'])}</p>
    </div>
  </section>

  <section id="faq" style="padding-top:24px">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{esc(s['title'])}</span><h2>{esc(s['faq_heading'])}</h2><p>{esc(s['subtitles'][0])}</p>{note}</div>
      <div class="faq">{qa}</div>
    </div>
  </section>

  <section id="contact" style="padding-top:24px">
    <div class="wrap">
      <div class="contact-card reveal">
        <img src="{a}icon-512.png" alt="" width="72" height="72">
        <h2>{esc(s['contact_title'])}</h2>
        <p>{esc(s['contact_text'])}</p>
        <a class="btn btn-primary" href="{esc(mailto(c))}">{icon('mail')}{esc(s['contact_button'])}</a>
        <small>{CONTACT_EMAIL}</small>
      </div>
    </div>
  </section>
</main>
""" + bottom(c, lang, "home")


# ---------- Legal pages: Markdown to HTML, text untouched ----------
def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)

    def anchor(m: re.Match) -> str:
        label, url = m[1], m[2]
        if url in LEGAL:
            url += ".html"
        return f'<a href="{esc(url)}">{label}</a>'

    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", anchor, out)
    return out.replace(CONTACT_EMAIL, f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>')


def heading_id(text: str) -> str:
    """The same ids GitHub Pages made from the Markdown before, so old #links still work."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def join_lines(lines: list[str]) -> str:
    """Joins wrapped lines, without adding a space between two CJK characters."""
    out = lines[0]
    for line in lines[1:]:
        cjk = re.search(r"[\u3000-\u9fff\uff00-\uffef]$", out) and re.match(r"[\u3000-\u9fff\uff00-\uffef]", line)
        out += ("" if cjk else " ") + line
    return out


def parse_legal(text: str) -> dict:
    blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", text.strip())]
    doc = {"title": "", "date": "", "intro": "", "sections": [], "links": []}
    for i, block in enumerate(blocks):
        if i == 0 and "](" in block and " | " in block:
            continue  # language row: the menu and the footer show it now
        if block.startswith("# "):
            doc["title"] = block[2:].strip()
            continue
        if not doc["sections"] and not doc["date"] and re.fullmatch(r"\*\*.+\*\*", block):
            doc["date"] = block.strip("*")
            continue
        if i == len(blocks) - 1 and block.startswith("[←"):
            doc["links"] = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", block)
            continue
        if block.startswith("## "):
            head, _, rest = block.partition("\n")
            doc["sections"].append([head[3:].strip(), ""])
            block = rest.strip("\n")
            if not block:
                continue
        lines = [x.strip() for x in block.split("\n")]
        rendered, para, items = "", [], []
        for line in lines:
            if line.startswith("- "):
                items.append([line[2:]])
            elif items:
                items[-1].append(line)
            else:
                para.append(line)
        if para:
            rendered += f"<p>{inline(join_lines(para))}</p>"
        if items:
            rendered += "<ul>" + "".join(f"<li>{inline(join_lines(x))}</li>" for x in items) + "</ul>"
        if re.match(r"#|\d+\. |>|\||-{3}", lines[0]):
            raise ValueError(f"Markdown this converter doesn't know: {lines[0]!r}")
        if doc["sections"]:
            doc["sections"][-1][1] += rendered
        else:
            doc["intro"] += rendered
    if not (doc["title"] and doc["date"] and doc["sections"] and len(doc["links"]) == 2):
        raise ValueError("legal page is missing its title, date, sections or links")
    return doc


def legal_page(c: dict, lang: str, page: str) -> str:
    d = parse_legal((ROOT / "legal" / lang / f"{page}.md").read_text(encoding="utf-8"))
    toc = "".join(f'<li><a href="#{heading_id(t)}">{esc(t)}</a></li>' for t, _ in d["sections"])
    body = "".join(
        f'<section{" class=\"summary\"" if page == "privacy_policy" and i == 1 else ""}><h2 id="{heading_id(t)}">{esc(t)}</h2>{x}</section>'
        for i, (t, x) in enumerate(d["sections"]))
    back, other = d["links"]
    plain = re.sub(r"<[^>]+>", "", d["sections"][0][1])
    return top(c, lang, page, d["title"], html.unescape(plain)[:200]) + f"""
<main id="main">
  <div class="legal-hero">
    <div class="wrap">
      <a class="crumb" href="index.html">{esc(back[0])}</a>
      <h1 id="{heading_id(d['title'])}">{esc(d['title'])}</h1>
      <p class="meta">{esc(d['date'])}</p>
    </div>
  </div>
  <div class="wrap legal">
    <aside class="toc" aria-label="{esc(c['toc'])}"><strong>{esc(c['toc'])}</strong><ol>{toc}</ol></aside>
    <article class="doc">
      {d['intro']}{body}
      <div class="doc-foot">
        <a class="btn btn-ghost btn-small" href="{other[1]}.html">{esc(other[0])}</a>
        <a class="btn btn-primary btn-small" href="{esc(mailto(c))}">{icon('mail')}{esc(c['support']['contact_button'])}</a>
      </div>
    </article>
  </div>
</main>
""" + bottom(c, lang, page)


def main() -> int:
    for lang in LANGS:
        C[lang] = json.loads((ROOT / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
        if shape(C[lang]) != shape(C[LANGS[0]]):
            print(f"i18n/{lang}.json doesn't have the same parts as i18n/{LANGS[0]}.json", file=sys.stderr)
            return 1
    for lang in LANGS:
        folder = ROOT if lang == LANGS[0] else ROOT / lang
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(home_page(C[lang], lang), encoding="utf-8")
        for page in LEGAL:
            (folder / f"{page}.html").write_text(legal_page(C[lang], lang, page), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {len(LANGS) * 3} pages in {len(LANGS)} languages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
