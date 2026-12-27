"""Rebuild martinbchang.com in the Twelve Holdings design language.

Reads the previous hand-written pages from orig/ (prose, notes and the table of
contents are kept exactly as they were), re-wraps them in the new shell, and
drops the inline-SVG figures into the argument at the right paragraphs.
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ORIG = HERE / "orig"
OUT = Path("/Users/martin/Public/Code/metamorphosis")
sys.path.insert(0, str(HERE))
import figures as F  # noqa: E402

SITE = "https://martinbchang.com"
CREDIT = "Twelve Research Pte. Ltd."
VERIFY = "hG10MzplyDAoDQGPlaFjfjShqfMACpvXPAi-m7RFS2U"
FONTS = ("https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300..700"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..700&display=swap")

PAGES = [
    dict(file="index.html", nav="Introduction", n="00", part=None,
         title="Metamorphosis", sub="From Teraflops to Gigawatts",
         head="Metamorphosis: From Teraflops to Gigawatts",
         desc=("An essay by Martin B. Chang on how hyperscaler capital expenditure is converting "
               "the largest technology companies into infrastructure utilities — and why the "
               "market cannot yet price it.")),
    dict(file="part-1.html", nav="The Right Metric", n="01", part="Part I",
         title="The Right Metric",
         desc=("Capital expenditure compounds at 1.7–1.8× a year until it breaks on physics, not "
               "financing. Three tiers of capacity, nuclear plants restarted with the builders' "
               "own money, and capital intensity that no longer looks like software.")),
    dict(file="part-2.html", nav="The Demand Is Pre-Sold", n="02", part="Part II",
         title="The Demand Is Pre-Sold",
         desc=("Oracle's US$553 billion of signed obligations, Microsoft's US$80 billion unserved "
               "backlog, AWS monetising capacity on arrival — and demand graded by who actually "
               "stands behind the contract.")),
    dict(file="part-3.html", nav="Why the Market Cannot See It", n="03", part="Part III",
         title="Why the Market Cannot See It",
         desc=("The software-era toolkit reads a utility buildout as value destruction. From PUE "
               "arithmetic to scarcity rent: counting, in watts, what the accounts cannot yet see.")),
    dict(file="part-4.html", nav="The Casualties, and the Rebuttals", n="04", part="Part IV",
         title="The Casualties, and the Rebuttals",
         desc=("Record backlog on one axis, record default insurance on the other. Oracle, OpenAI, "
               "the neoclouds and circular financing — then the two rebuttals that actually "
               "threaten this essay.")),
    dict(file="part-5.html", nav="What the World Looks Like If This Is Right", n="05", part="Part V",
         title="What the World Looks Like If This Is Right",
         desc=("The fourth great network buildout of the industrial era, built pre-sold by the most "
               "profitable companies in history. The instruments always change last.")),
    dict(file="works-cited.html", nav="Works Cited", n="§", part="Reference",
         title="Works Cited",
         desc="Sources for Metamorphosis: company filings, earnings materials, research and reporting."),
]
BY_FILE = {p["file"]: p for p in PAGES}


# ───────────────────────────────────────────────────────────────── figures

def figure(num, fid, title, svg, desc, source):
    return f'''
      <figure class="fig" id="{fid}">
        <div class="fig-head">
          <p class="fig-num">Figure {num}</p>
          <h3>{title}</h3>
        </div>
        <div class="fig-plot">{svg}</div>
        <figcaption>
          <p class="fig-desc">{desc}</p>
          <p class="fig-hint">Scroll the chart sideways to see all of it.</p>
          <p class="fig-credit">Chart by <strong>{CREDIT}</strong> · {source}</p>
        </figcaption>
      </figure>
'''


FIGURES = {
    "index.html": [(
        "Bringing the four companies",
        figure(1, "fig-1", "Four announcements, one fortnight", F.fig_announcements(),
               "Every one of the four largest cloud builders guided 2026 capital expenditure far "
               "above what it had just spent, and every one of them was marked down for it. The "
               "combined guide is roughly US$695 billion against US$413 billion the year before: "
               "68% growth on a year that was itself an all-time record.",
               "Data: company results and guidance, Q4 2025 and FY2026 Q3. Alphabet and Meta are "
               "guidance midpoints; Microsoft's 2026 figure is the April 2026 guide; 2025 Microsoft "
               "is a calendar-year reconstruction. Share-price moves as reported."),
    )],
    "part-1.html": [
        ("something like a straight line",
         figure(2, "fig-2", "The dollar line, and where it is pointed", F.fig_staircase(),
                "Aggregate capital expenditure across the four largest cloud providers has "
                "compounded at 1.7–1.8× a year for three years running. Sell-side estimates for "
                "2027 start above a trillion dollars; the range on the right is the disagreement, "
                "not the forecast. Goldman Sachs's baseline already assumes the growth rate "
                "decelerates and still arrives at US$7.6 trillion of cumulative investment between "
                "2026 and 2031.",
                "Data: company filings and guidance; Morgan Stanley and Goldman Sachs 2027 "
                "estimates; Goldman Sachs Global Institute, <em>Tracking Trillions</em>.")),
        ("reading the right numbers in the right units",
         figure(3, "fig-3", "Capital intensity leaves the software era", F.fig_intensity(),
                "Capital expenditure as a share of revenue ran near 10% across the software era — "
                "the whole asset-light model rested on that number staying small. It now runs "
                "between 45% and 57%. That is not the profile of a software buildout; it is the "
                "profile of a railroad, a fibre network or a utility in a generation cycle.",
                "Data: company filings. FY2015 capital intensity: Microsoft 6%, Alphabet 13%, "
                "Meta 14%. 2026 figures are guidance against current-year revenue estimates. "
                "Amazon sits outside the band because most of its revenue is retail.")),
    ],
    "part-2.html": [(
        "signed take-or-pay commitments from the largest technology companies in the world",
        figure(4, "fig-4", "The order book, graded by who stands behind it", F.fig_orderbook(),
               "Stacking the evidence by contractual weight gives you half a trillion dollars of "
               "signed obligations on the books of companies that have not finished the buildings "
               "to serve them. Grading the same bars by counterparty is the part the market skips: "
               "the self-funded and investment-grade majority is being priced at the same discount "
               "as venture-stage ambition.",
               "Data: Oracle Q4 FY2026 results; CoreWeave Q1 2026 results; Microsoft FY2026 "
               "earnings calls; Amazon Q4 2025. Tiers are the author's grading, by who is "
               "contractually obliged to pay."),
    )],
    "part-3.html": [
        ("2.5 million top-end accelerators",
         figure(5, "fig-5", "What a gigawatt actually buys", F.fig_gigawatt(),
                "A gigawatt is quoted at the meter, not at the chip. At a PUE of 1.25, about 800 MW "
                "of it reaches the IT load, and each H100-class GPU costs roughly 1.5 kW of total "
                "facility power once cooling and conversion are included. That is the arithmetic "
                "that turns a power figure into a fleet — and one company's single year of "
                "additions into two and a half million accelerators.",
                "Author's calculation, from disclosed figures: Amazon's 3.9 GW of 2025 additions; "
                "an H100-class board at about 700 W, roughly 1.2 kW per GPU of IT load; Energy "
                "Market Authority of Singapore for the national comparison.")),
        ("and a chip that dies in six years",
         figure(6, "fig-6", "US$50 billion in, US$25–30 billion per contracted gigawatt back",
                F.fig_payback(),
                "Both sides of a gigawatt, on the same scale. Roughly US$35 billion of the capital "
                "is chips depreciating over five to six years and US$10–15 billion is shell, land "
                "and power that lasts thirty. Against that, realistic utilisation returns about "
                "US$8 billion a year and signed contracts imply US$5.5–6 billion — which puts spot "
                "pricing at approximately breakeven with the chips' own depreciation schedule. The "
                "take-or-pay contract, not the chip, is the asset.",
                "Author's calculation, cross-checked against CoreWeave's disclosed US$99.4 billion "
                "backlog on 3.5 contracted GW (≈US$28 billion per GW).")),
        ("86 GW of firm, 24/7 supply",
         figure(7, "fig-7", "Eighty-six gigawatts, fewer than four of them firm", F.fig_firmpower(),
                "Aggregate generation is not the constraint; firm generation is. Solar is 51% of "
                "what the United States adds in 2026 and battery storage another 28%, while net new "
                "gas comes in under 4 GW and new nuclear at zero. Set that against a year of AI "
                "load that wants power at 90%-plus uptime and the binding number is not 86 "
                "gigawatts. It is roughly four.",
                "Data: US utility-scale capacity additions for 2026; author's calculation for the "
                "14 GW of AI load implied by US$700 billion of capital at about US$50 billion per "
                "gigawatt.")),
    ],
    "part-4.html": [
        ("Record demand on one axis, but record default insurance on the other",
         figure(8, "fig-8", "Record demand on one axis, record default insurance on the other",
                F.fig_oracle(),
                "The same company, read three ways in the same year. Bookings at a record, free "
                "cash flow deeply negative while the buildings go up, and five-year protection "
                "against its own default at the highest level it has ever traded. The credit market "
                "is not disputing the demand; it is pricing who has to pay for it.",
                "Data: Oracle Q4 and FY2026 results, 10 June 2026; S&amp;P Global Ratings, July 2026; "
                "credit default swap levels as reported. The FY2025 obligation figure is implied by "
                "the disclosed 325% growth rate.")),
        ("credit exposure wearing a growth costume",
         figure(9, "fig-9", "What OpenAI earns against what it has promised", F.fig_openai(),
                "On a log scale, because a linear one cannot hold both. Revenue has grown "
                "extraordinarily — roughly 3.5× in two years — and is still two orders of magnitude "
                "below the infrastructure commitments signed against it. This is the tier-three "
                "problem stated plainly, and it is the honest limit on the word <em>pre-sold</em>.",
                "Data: reported OpenAI revenue and annualised run-rate; reported infrastructure "
                "commitments; HSBC funding-gap estimate.")),
        ("requires capital markets to keep the faith until cash generation catches up",
         figure(10, "fig-10", "The chain", F.fig_circular(),
                "Every arrow here is a rational, individually defensible transaction. Drawn "
                "together they form a loop in which the backlog that lifts the valuations is also "
                "the collateral that raises the capital. Nothing about the structure is fraudulent; "
                "it simply requires the capital markets to keep the faith until cash generation "
                "catches up with the commitments.",
                "Data: company disclosures and reported transactions, as cited in the notes to this "
                "part. Arrows show the direction of capital or of goods, not the sequence in time.")),
    ],
    "part-5.html": [(
        "after the steel is already in the ground",
        figure(11, "fig-11", "The fourth great network buildout", F.fig_buildouts(),
               "Each of the first three consumed a scandalous share of national capital, was called "
               "a bubble mid-construction, and forced finance to invent an instrument it did not "
               "have: railroad accounting produced depreciation, utility regulation produced the "
               "rate base, and fibre produced a generation of write-downs. The fourth is being "
               "built pre-sold. The instrument it will force has not been named yet.",
               "Periods are indicative rather than precise, and mark the decades of heaviest "
               "construction in each buildout."),
    )],
}


# ───────────────────────────────────────────────────────────── extraction

def read(name):
    return (ORIG / name).read_text(encoding="utf-8")


def between(s, a, b):
    i = s.index(a) + len(a)
    return s[i:s.index(b, i)]


def clean_body(body):
    """Strip the old spacer/rule furniture; keep the prose exactly as written."""
    body = re.sub(r'\s*<div class="spacer-\d+"></div>', "", body)
    body = re.sub(r'\s*<hr class="separator(?: wide)?">', "", body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.strip()


def notes_block(src):
    """The endnotes, re-emitted as an <ol> that starts at the right number."""
    if '<div class="footnotes">' not in src:
        return ""
    block = between(src, '<div class="footnotes">', "</div>")
    items = re.search(r"<ol[^>]*>(.*)</ol>", block, re.S).group(1).strip()
    first = re.search(r'id="fn(\d+)"', items)
    start = f' start="{first.group(1)}"' if first else ""
    return f'<ol{start}>\n{items}\n        </ol>'


def extract(name):
    src = read(name)
    page = dict(BY_FILE[name])
    open_tag = '<div class="entry-content works-cited">' if name == "works-cited.html" \
        else '<div class="entry-content">'
    content = src[src.index(open_tag) + len(open_tag):]
    for stop in ('<nav class="series-nav">', "</div>\n  </article>"):
        if stop in content:
            content = content[:content.index(stop)]
            break

    page["front"] = ""
    if '<aside class="frontmatter">' in content:
        aside = between(content, '<aside class="frontmatter">', "</aside>")
        content = content.replace('<aside class="frontmatter">' + aside + "</aside>", "")
        page["front"] = aside.strip()

    page["toc"] = []
    if name == "index.html":
        for item in re.findall(r'<div class="toc-item">(.*?)</div>', content, re.S):
            num = re.search(r'<span class="toc-num">(.*?)</span>', item, re.S).group(1).strip()
            ttl = re.search(r'<span class="toc-title">(.*?)</span>', item, re.S).group(1).strip()
            dsc = re.search(r'<span class="toc-desc">(.*?)</span>', item, re.S)
            href = re.search(r'href="([^"]+)"', ttl).group(1)
            label = re.sub(r"<[^>]+>", "", ttl).replace("[this page]", "").strip()
            page["toc"].append(dict(num=num, href=href, title=label,
                                    desc=dsc.group(1).strip() if dsc else ""))
        content = re.sub(r'\s*<h2>Table of Contents</h2>.*?(?=<div class="spacer-20">)',
                         "", content, flags=re.S)

    # the acknowledgements that sit at the foot of the introduction and part five
    page["closing"] = ""
    fine = re.findall(r'<p class="fine-print[^"]*">.*?</p>', src, re.S)
    if fine:
        for f in fine:
            content = content.replace(f, "")
        page["closing"] = "\n        ".join(
            f.replace('class="fine-print dedication-line"', 'class="dedication-line"')
             .replace(' class="fine-print"', "")
            for f in fine)

    page["body"] = clean_body(content)
    page["notes"] = notes_block(src)
    page["count"] = len(re.findall(r'<li id="fn\d+"', src))
    return page


# ───────────────────────────────────────────────────────────────── shell

def nav_links(cur):
    out = []
    for p in PAGES:
        href = p["file"]
        label = p["nav"]
        mark = ' aria-current="page"' if p["file"] == cur else ""
        out.append(f'      <li><a href="{href}"{mark}><span class="n">{p["n"]}</span>{label}</a></li>')
    return "\n".join(out)


def head(page, canonical, extra=""):
    title = page.get("head") or f'{page["title"]} · Metamorphosis'
    if page["file"] != "index.html":
        title = f'{page["part"]} · {page["title"]} — Metamorphosis'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="{VERIFY}">
<title>{title}</title>
<meta name="description" content="{page["desc"]}">
<meta name="author" content="Martin B. Chang">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Metamorphosis">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{page["desc"]}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/og-metamorphosis.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Metamorphosis: From Teraflops to Gigawatts, an essay by Martin B. Chang">
<meta property="article:author" content="Martin B. Chang">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{page["desc"]}">
<meta name="twitter:image" content="{SITE}/og-metamorphosis.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#e2e1dc">
<link rel="stylesheet" href="style.css?v=3">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="hd" id="hd">
  <div class="wrap hd-in">
    <a class="brand" href="index.html" aria-label="Martin B. Chang, home">
      <span class="mark" aria-hidden="true"><i>[</i>M<i>]</i></span>
      <span class="word">Martin B. Chang</span>
    </a>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">
      <span class="menu-bars" aria-hidden="true"></span><span class="sr">Menu</span>
    </button>
    <nav class="nav" id="nav" aria-label="Main">
      <a href="index.html">The essay</a>
      <a href="index.html#contents">Contents</a>
      <a href="works-cited.html">Works cited</a>
      <a class="nav-cta" href="metamorphosis.pdf">Full PDF</a>
    </nav>
  </div>
</header>

<main id="main">
'''


FOOT = '''
<footer class="ft">
  <div class="wrap">
    <div class="ft-top">
      <div class="ft-brand">
        <a class="brand" href="index.html" aria-label="Martin B. Chang, home">
          <span class="mark" aria-hidden="true"><i>[</i>M<i>]</i></span>
          <span class="word">Martin B. Chang</span>
        </a>
        <p>An essay on the conversion of the largest technology companies into infrastructure
          utilities. Written in Singapore, 2026.</p>
      </div>
      <div class="ft-cols">
        <div>
          <h2>The essay</h2>
          <ul>
            <li><a href="index.html">Introduction</a></li>
            <li><a href="part-1.html">I. The Right Metric</a></li>
            <li><a href="part-2.html">II. The Demand Is Pre-Sold</a></li>
            <li><a href="part-3.html">III. Why the Market Cannot See It</a></li>
            <li><a href="part-4.html">IV. The Casualties, and the Rebuttals</a></li>
            <li><a href="part-5.html">V. What the World Looks Like If This Is Right</a></li>
          </ul>
        </div>
        <div>
          <h2>Reference</h2>
          <ul>
            <li><a href="works-cited.html">Works cited</a></li>
            <li><a href="index.html#contents">Contents</a></li>
            <li><a href="metamorphosis.pdf">Full essay as PDF</a></li>
          </ul>
        </div>
        <div>
          <h2>Elsewhere</h2>
          <ul>
            <li><a href="https://twelveholdings.org" rel="noopener">Twelve Holdings</a></li>
            <li><a href="mailto:martin@twelveresearch.com">martin@twelveresearch.com</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="ft-bottom">
      <span>&copy; 2026 Martin B. Chang &middot; Singapore</span>
      <span>Figures by Twelve Research Pte. Ltd. Nothing here is investment advice.</span>
    </div>
  </div>
</footer>

<script src="scene.js?v=3" defer></script>
</body>
</html>
'''


LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Metamorphosis: From Teraflops to Gigawatts",
  "datePublished": "2026-07-01",
  "image": "https://martinbchang.com/og-metamorphosis.jpg",
  "articleSection": ["AI infrastructure", "Capital expenditure", "Energy"],
  "author": {
    "@type": "Person",
    "name": "Martin B. Chang",
    "alternateName": ["Martin B Chang", "Martin Chang"],
    "givenName": "Martin",
    "familyName": "Chang",
    "url": "https://martinbchang.com/"
  },
  "publisher": {
    "@type": "Person",
    "name": "Martin B. Chang"
  },
  "mainEntityOfPage": "https://martinbchang.com/"
}
</script>
'''


def place_figures(name, body):
    for anchor, html in FIGURES.get(name, []):
        i = body.find(anchor)
        if i < 0:
            raise SystemExit(f"anchor not found in {name}: {anchor!r}")
        j = body.index("</p>", i) + len("</p>")
        body = body[:j] + "\n" + html + body[j:]
    return body


def build(page):
    name = page["file"]
    is_front = name == "index.html"
    canonical = SITE + "/" if is_front else f"{SITE}/{name}"
    out = [head(page, canonical, LD if is_front else "")]

    cls = "essay-head" if is_front else "essay-head part-head"
    out.append(f'<header class="{cls}">\n  <div class="wrap">\n')
    if is_front:
        out.append('    <div class="sprites" data-sprites title="Tap to send a surge"></div>\n')
        out.append('    <p class="eyebrow">Martin B. Chang &middot; An essay in five parts</p>\n')
        out.append('    <h1>Metamorphosis</h1>\n')
        out.append('    <p class="sub">From Teraflops to Gigawatts</p>\n')
        out.append('    <p class="meta"><span>Singapore, July 2026</span><span>Five parts</span>'
                   '<span>106 notes</span><span>11 figures</span></p>\n')
        out.append('''    <div class="actions">
      <a class="btn btn-dark" href="part-1.html">Start reading</a>
      <a class="btn" href="#contents">Contents</a>
      <a class="btn" href="metamorphosis.pdf">Full PDF</a>
    </div>\n''')
    else:
        out.append(f'    <p class="eyebrow">Metamorphosis &middot; {page["part"]}</p>\n')
        out.append(f'    <h1>{page["title"]}</h1>\n')
        meta = "<span>Martin B. Chang</span><span>Singapore, July 2026</span>"
        if page["count"]:
            meta += f'<span>{page["count"]} notes</span>'
        out.append(f'    <p class="meta">{meta}</p>\n')
    out.append("  </div>\n</header>\n\n")

    out.append('<nav class="rail" aria-label="Parts of the essay">\n  <ol>\n'
               + nav_links(name) + "\n  </ol>\n</nav>\n\n")

    out.append('<div class="article">\n  <div class="wrap">\n    <div class="measure">\n')
    if page["front"]:
        out.append(f'      <aside class="front-matter">\n        {page["front"]}\n      </aside>\n\n')
    prose_cls = "prose cited" if name == "works-cited.html" else "prose"
    body = place_figures(name, page["body"])
    out.append(f'      <article class="{prose_cls}">\n      {body}\n      </article>\n')
    # previous and next
    order = [p["file"] for p in PAGES]
    i = order.index(name)
    prev = PAGES[i - 1] if i > 0 else None
    nxt = PAGES[i + 1] if i + 1 < len(PAGES) else None
    out.append('\n      <nav class="series" aria-label="Previous and next">\n')
    if prev:
        out.append(f'        <a class="prev" href="{prev["file"]}"><span class="k">&larr; Previous'
                   f'</span><span class="t">{prev["nav"]}</span></a>\n')
    if nxt:
        kind = "Reference" if nxt["file"] == "works-cited.html" else "Next"
        out.append(f'        <a class="next" href="{nxt["file"]}"><span class="k">{kind} &rarr;'
                   f'</span><span class="t">{nxt["nav"]}</span></a>\n')
    else:
        out.append('        <a class="next" href="index.html"><span class="k">Start over &rarr;'
                   '</span><span class="t">Introduction</span></a>\n')
    out.append("      </nav>\n")

    if page["notes"]:
        out.append(f'''
      <section class="notes" aria-label="Notes">
        <p class="eyebrow">Notes</p>
        {page["notes"]}
      </section>
''')
    if page["closing"]:
        out.append(f'\n      <div class="closing">\n        {page["closing"]}\n      </div>\n')
    out.append('''
      <p class="origin">Metamorphosis &middot; Martin B. Chang &middot; Singapore, 2026.
        Figures by <a href="https://twelveholdings.org" rel="noopener">Twelve Research Pte. Ltd.</a>
        <a href="metamorphosis.pdf">Read the whole essay as a PDF</a>.</p>
''')
    out.append("    </div>\n  </div>\n</div>\n")

    if is_front and page["toc"]:
        out.append('\n<section class="contents" id="contents">\n  <div class="wrap">\n')
        out.append('    <p class="eyebrow">Contents</p>\n')
        out.append('    <h2>Five parts, one escalating argument.</h2>\n')
        out.append('    <p class="lede">Each part is meant to stand on its own, though the essay is '
                   'written as one argument &mdash; gigawatts and contracted dollars, section by '
                   'section &mdash; and is best read in order.</p>\n')
        out.append('    <ol class="toc">\n')
        for item in page["toc"]:
            if item["href"] == "index.html":
                continue
            out.append(f'      <li><a href="{item["href"]}"><span class="tn">{item["num"]}</span>'
                       f'<span class="tt">{item["title"]}</span>'
                       f'<span class="td">{item["desc"]}</span></a></li>\n')
        out.append("    </ol>\n  </div>\n</section>\n")

    out.append("</main>\n")
    out.append(FOOT)
    return "".join(out)


def main():
    for p in PAGES:
        page = extract(p["file"])
        (OUT / p["file"]).write_text(build(page), encoding="utf-8")
        print(f'{p["file"]:<18} notes={page["count"]:<4} '
              f'figures={len(FIGURES.get(p["file"], []))} '
              f'{len(build(page)):,} bytes')


if __name__ == "__main__":
    main()
