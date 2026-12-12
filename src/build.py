#!/usr/bin/env python3
"""Builds the static site from src/content/*.md and src/data/*.json into the repository root.

Usage:  pip install markdown   then   python3 src/build.py
"""
import datetime, html, json, pathlib, re
import markdown

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
# Public address of the site. Change this one line if the repository or account is renamed.
SITE_URL = "https://mzeeshan-phd.github.io"
SITE_TITLE = "Muhammad Zeeshan"
NAV = [("Home", "/"), ("Research", "/research/"), ("Publications", "/publications/"),
       ("Funding", "/funding/"), ("Teaching", "/teaching/"),
       ("Service", "/service/"), ("Supervision", "/supervision/"), ("CV", "/cv/")]
PAGES = ["index", "research", "publications", "funding", "teaching", "service", "cv", "supervision", "news"]
# Old addresses that now point somewhere else.
REDIRECTS = {"/group/": "/supervision/", "/awards/": "/cv/", "/services/": "/service/", "/contact/": "/"}

# Key numbers on the home page.
STATS = [("40", "peer-reviewed papers"), ("1,291", "citations (Google Scholar)"), ("18", "h-index (Scopus)"),
         ("16", "MS theses completed"), ("10", "current MS and Ph.D. students"), ("4 yrs", "industry R&D as PI")]
# Key numbers on the Supervision page.
SUPSTATS = [("16", "MS theses completed"), ("8", "MS students in progress"), ("2", "Ph.D. students in progress"),
            ("10", "undergraduate projects"), ("35", "thesis committees"), ("100+", "projects evaluated")]
# Latest items on the home page; the full list is in content/news.md.
HOME_NEWS = [
    ("Nov 2026", "Two papers accepted at IEEE ICoDT2 2026, Islamabad"),
    ("Feb 2026", "Two papers published at ICACS 2026, Lahore"),
    ("2026", "MoHERI research grant approved: Secure and Explainable AI-Enabled IoMT Frameworks for Decision Support in Smart Healthcare Systems (Co-Principal Investigator, 2026 – 2028)"),
    ("Sep 2025", "Joined Sohar University, Oman, as Associate Professor"),
    ("May 2025", "Two papers published at AIIT 2025"),
    ("2025", "Article published in the Journal of the Franklin Institute"),
    ("2025", "Article published in Algorithms"),
    ("2025", "Paper published at IEEE HONET 2025"),
]
# Research students supervised by the site owner, marked with * in author lists.
STUDENTS = ["M. A. Bilal", "M. Luqman", "Z. Rihan", "A. Maryam", "N. Fatima", "Z. Khalid", "A. Akram",
            "Y. Nadeem", "H. Ali", "B. Javaid", "M. A. S. Khan", "A. Basit"]

PUBS = json.loads((SRC / "data" / "publications.json").read_text(encoding="utf-8"))


def esc(s):
    return html.escape(s, quote=False)


def authors_html(a):
    a = esc(a)
    for s in STUDENTS:
        a = re.sub(r"(?<![A-Z]\. )\b" + re.escape(s) + r"\b", s + "*", a)
    return a.replace("M. Zeeshan", "<u>M. Zeeshan</u>")


def bib_key(p, used):
    last = re.sub(r"[^A-Za-z]", "", p["authors"].split(",")[0].split()[-1]) or "anon"
    word = next((w for w in re.findall(r"[A-Za-z]+", p["title"]) if len(w) > 3), "paper")
    key = f"{last.lower()}{p['year']}{word.lower()}"
    k, n = key, 1
    while k in used:
        n += 1
        k = f"{key}{chr(96 + n)}"
    used.add(k)
    return k


def bib_entry(p, key):
    authors = re.sub(r",?\s+and\s+", ", ", p["authors"]).split(", ")
    f = {"author": " and ".join(a.strip() for a in authors), "title": "{" + p["title"] + "}", "year": str(p["year"])}
    det = p.get("details") or ""
    venue = p["venue"]
    m = re.search(r",\s*pp\.\s*([\d–\- ]+)$", venue)
    if m:
        f["pages"] = m.group(1).replace("–", "--").replace(" ", "")
        venue = venue[:m.start()]
    for pat, name in ((r"vol\. ([^,]+)", "volume"), (r"no\. ([^,]+)", "number"),
                      (r"pp\. ([^,]+)", "pages"), (r"art\. ([^,]+)", "articleno")):
        mm = re.search(pat, det)
        if mm:
            f[name] = mm.group(1).replace("–", "--")
    if p["type"] == "journal":
        kind, f["journal"] = "article", venue
    else:
        kind, f["booktitle"] = "inproceedings", re.sub(r"^Proc\. ", "", venue)
        f["publisher"] = "IEEE"
    if p.get("doi"):
        f["doi"] = p["doi"]
    elif p.get("url"):
        f["url"] = p["url"]
    if p.get("status") == "accepted":
        f["note"] = "Accepted"
    order = ["author", "title", "journal", "booktitle", "volume", "number", "articleno", "pages",
             "year", "publisher", "doi", "url", "note"]
    f = {k: v.replace("&", r"\&") for k, v in f.items()}
    body = ",\n".join(f"  {k} = {{{f[k]}}}" if k != "title" else f"  title = {f[k]}" for k in order if k in f)
    return f"@{kind}{{{key},\n{body}\n}}"


BIB = {}


def build_bib():
    used = set()
    for p in sorted(PUBS, key=lambda p: (-p["year"], p["type"] != "journal")):
        BIB[id(p)] = bib_entry(p, bib_key(p, used))
    return "\n\n".join(BIB[id(p)] for p in sorted(PUBS, key=lambda p: (-p["year"], p["type"] != "journal"))) + "\n"


def pub_row(p, show_citations=False):
    label = f"{esc(p['label'])} ’{str(p['year'])[2:]}"
    venue = esc(p["venue"]) + (", " + esc(p["details"]) if p.get("details") else "")
    tags = ""
    if p.get("status") == "accepted":
        tags += '<span class="tag">accepted</span>'
    if show_citations and p.get("citations"):
        tags += f'<span class="tag">cited {p["citations"]} times</span>'
    if p.get("doi"):
        link = f' &middot; <a href="https://doi.org/{p["doi"]}">doi</a>'
    elif p.get("url"):
        link = f' &middot; <a href="{esc(p["url"])}">IEEE Xplore</a>'
    else:
        link = ""
    if id(p) in BIB:
        link += (' &middot; <details class="bib"><summary>BibTeX</summary><pre>'
                 + esc(BIB[id(p)]) + "</pre></details>")
    return (f'<tr><td class="v">{label}</td><td><span class="t">{esc(p["title"])}</span>{tags}'
            f'<span class="a">{authors_html(p["authors"])}</span>'
            f'<span class="d">{venue}{link}</span></td></tr>')


def selected_html():
    sel = [p for p in PUBS if p.get("selected")]
    sel.sort(key=lambda p: (p["type"] != "journal", -p["citations"]))
    return '<table class="pubs">' + "".join(pub_row(p, True) for p in sel) + "</table>"


def publist_html():
    rows, year = [], None
    for p in sorted(PUBS, key=lambda p: (-p["year"], p["type"] != "journal")):
        if p["year"] != year:
            year = p["year"]
            rows.append(f'<tr class="yr"><td colspan="2">{year}</td></tr>')
        rows.append(pub_row(p))
    return '<table class="pubs">' + "".join(rows) + "</table>"


def blocks():
    stats = '<div class="stats">' + "".join(
        f"<div><b>{esc(n)}</b><span>{esc(t)}</span></div>" for n, t in STATS) + "</div>"
    news = '<ul class="news">' + "".join(
        f"<li><i>{esc(d)}</i>{esc(t)}</li>" for d, t in HOME_NEWS) + "</ul>"
    supstats = '<div class="stats">' + "".join(
        f"<div><b>{esc(n)}</b><span>{esc(t)}</span></div>" for n, t in SUPSTATS) + "</div>"
    return {"SUPSTATS": supstats, "STATS": stats, "NEWS": news, "SELECTED": selected_html(), "PUBLIST": publist_html()}


JSONLD = {
    "@context": "https://schema.org", "@type": "Person", "name": "Muhammad Zeeshan",
    "honorificSuffix": "PhD, SMIEEE", "jobTitle": "Associate Professor", "url": SITE_URL + "/",
    "image": SITE_URL + "/images/profile.jpg", "email": "mailto:muhammad.zeeshan@ieee.org",
    "worksFor": {"@type": "CollegeOrUniversity", "name": "Sohar University",
                 "address": {"@type": "PostalAddress", "addressLocality": "Sohar", "addressCountry": "OM"}},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "National University of Sciences and Technology (NUST)"},
    "knowsAbout": ["Network security", "Intrusion detection", "Internet of Things security",
                   "Phishing detection", "Machine learning", "Computer networks"],
    "identifier": [{"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0003-4417-1365"},
                   {"@type": "PropertyValue", "propertyID": "Scopus Author ID", "value": "57214970753"}],
    "sameAs": ["https://scholar.google.com/citations?user=bIB6sP4AAAAJ&hl=en",
               "https://orcid.org/0000-0003-4417-1365",
               "https://www.scopus.com/authid/detail.uri?authorId=57214970753",
               "https://www.linkedin.com/in/zeeshanbhatti/"],
}


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines())
    return meta, m.group(2)


def relativise(page, url):
    # Internal links are written as "/path" and made relative here, so the site works
    # at any address. The 404 page gets full addresses.
    if url == "/404.html":
        prefix = SITE_URL + "/"
    else:
        prefix = "./" if url == "/" else "../"
    return re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{prefix}', page)


def label_cells(table):
    heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", table, re.S)]

    def row(m):
        i = iter(range(len(heads)))
        return re.sub(r"<td(?=[ >])", lambda c: '<td data-label="%s"' % html.escape(heads[next(i, 0)] if heads else ""),
                      m.group(0))
    return re.sub(r"<tr>(?:(?!</tr>).)*<td.*?</tr>", row, table, flags=re.S) if heads else table


def render(meta, body_html, today):
    url = meta["permalink"]
    nav = "\n".join('<a href="%s"%s>%s</a>' % (u, ' class="on" aria-current="page"' if url == u else "", esc(t)) for t, u in NAV)
    title = meta["title"]
    full_title = "Muhammad Zeeshan, PhD, SMIEEE" if url == "/" else f"{title} - {SITE_TITLE}"
    jsonld = ('<script type="application/ld+json">' + json.dumps(JSONLD) + "</script>") if url == "/" else ""
    page = (SRC / "layout.html").read_text(encoding="utf-8").format(
        full_title=html.escape(full_title), title=html.escape(title),
        description=html.escape(meta.get("description", "")), canonical=SITE_URL + url, nav=nav,
        content=body_html, year=today.year, updated_human=today.strftime("%B %Y"),
        site_url=SITE_URL, jsonld=jsonld)
    return relativise(page, url)


def main():
    today = datetime.date.today()
    (ROOT / "files" / "publications.bib").write_text(build_bib(), encoding="utf-8")
    urls, blk = [], blocks()
    for name in PAGES:
        meta, body = parse(SRC / "content" / f"{name}.md")
        body_html = markdown.markdown(body, extensions=["tables", "attr_list", "sane_lists", "smarty", "md_in_html"])
        for k, v in blk.items():
            body_html = body_html.replace("<p>{{%s}}</p>" % k, v)
        assert "{{" not in body_html, name
        body_html = re.sub(r"<table>.*?</table>", lambda m: '<div class="table-scroll">' + label_cells(m.group(0)) + "</div>",
                           body_html, flags=re.S)
        out = ROOT / meta["permalink"].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(meta, body_html, today), encoding="utf-8")
        urls.append(meta["permalink"])
    links = (SRC / "links.html").read_text(encoding="utf-8").format(site_url=SITE_URL, year=today.year)
    (ROOT / "links").mkdir(exist_ok=True)
    (ROOT / "links" / "index.html").write_text(links, encoding="utf-8")
    urls.append("/links/")
    meta = {"title": "Page Not Found", "permalink": "/404.html", "description": "Page not found."}
    (ROOT / "404.html").write_text(
        render(meta, '<p>Sorry, that page does not exist. Return to the <a href="/">home page</a>.</p>', today),
        encoding="utf-8")
    for old, new in REDIRECTS.items():
        d = ROOT / old.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        target = SITE_URL + new
        (d / "index.html").write_text(
            f'<!doctype html><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><link rel="canonical" href="{target}">'
            f'<meta http-equiv="refresh" content="0; url={target}"><p>This page has moved to <a href="{target}">{target}</a>.</p>\n')
    sm = "".join(f"<url><loc>{SITE_URL}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    (ROOT / ".nojekyll").write_text("")
    print("Built", len(urls), "pages")


if __name__ == "__main__":
    main()
