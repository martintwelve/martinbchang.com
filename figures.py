"""Inline-SVG figures for Metamorphosis (martinbchang.com).

No chart library, no client-side JavaScript: every figure is an SVG string the
builder drops straight into the page. Colours and type come from style.css, so
the figures restyle with the site. Every number is taken from the essay and its
notes; nothing here is invented.
"""

S1 = "var(--s1)"      # clay   — the thing the essay is pointing at
S1L = "var(--s1-30)"  # clay, washed out — guided or softer versions of it
S2 = "var(--s2)"      # blue   — the comparison series
CTX = "var(--s-ctx)"  # grey   — context that carries no identity
INK = "var(--ink)"


def svg(w, h, body, label, cls="chart-svg"):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg" class="{cls}">{body}</svg>')


def t(x, y, s, cls="c-tick", anchor="start", extra=""):
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, cls="c-grid", extra=""):
    return f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"{extra}/>'


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{fill}"{extra}/>'


def dot(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{extra}/>'


def arrowhead(fid, colour=S1):
    return (f'<marker id="{fid}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0.8 L9.5,5 L0,9.2 z" fill="{colour}"/></marker>')


def hatch(fid, colour=S1):
    return (f'<pattern id="{fid}" width="7" height="7" patternTransform="rotate(45)" '
            f'patternUnits="userSpaceOnUse">'
            f'<rect width="7" height="7" fill="{colour}" opacity="0.14"/>'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{colour}" stroke-width="2.4" opacity="0.75"/>'
            f'</pattern>')


def lin(v, lo, hi, p0, p1):
    return p0 + (v - lo) / (hi - lo) * (p1 - p0)


def swatch(x, y, fill, label, extra=""):
    return (rect(x, y - 9, 13, 13, fill, extra) + t(x + 20, y + 1.5, label, "c-legend"))


# ───────────────────────────────────────────────────── 1 · the four announcements

def fig_announcements():
    W, H = 1000, 430
    x0, x1 = 300, 756
    lo, hi = 0, 220
    px = lambda v: lin(v, lo, hi, x0, x1)
    rows = [
        ("Microsoft",  118.0, 190.0, "+61%", "\u221210% next session"),
        ("Alphabet",    91.4, 180.0, "+97%", "\u22127.4% next session"),
        ("Meta",        72.2, 125.0, "+73%", ""),
        ("Amazon",     131.8, 200.0, "+52%", "\u22128% next session"),
    ]
    o = [f'<defs>{arrowhead("ahA")}</defs>']
    o.append(t(x0, 44, "2025 ACTUAL", "c-head"))
    o.append(t(x1, 44, "2026 GUIDED", "c-head", "end"))
    o.append(t(812, 44, "SHARE PRICE, DAY ONE", "c-head"))
    for v in (0, 50, 100, 150, 200):
        o.append(line(px(v), 62, px(v), 330))
        o.append(t(px(v), 356, f"{v}" if v else "$0", "c-tick", "middle"))
    o.append(t(px(200) + 26, 356, "bn", "c-tick", "start"))
    y = 96
    for name, a, b, pct, react in rows:
        o.append(t(282, y + 6, name, "c-lab", "end"))
        o.append(line(px(a), y, px(b) - 9, y, "c-dumb", ' marker-end="url(#ahA)"'))
        o.append(dot(px(a), y, 6.5, "var(--bg)", f' stroke="{CTX}" stroke-width="2.5"'))
        o.append(t(px(a) - 14, y + 5, f"{a:,.0f}".rstrip("0").rstrip(".") if a % 1 == 0 else f"{a:,.1f}",
                   "c-tick", "end"))
        o.append(dot(px(b), y, 7.5, S1))
        o.append(t(px(b) + 15, y - 3, f"${b:,.0f}bn", "c-val"))
        o.append(t(px(b) + 15, y + 16, pct, "c-note"))
        if react:
            o.append(t(812, y + 5, react, "c-note"))
        y += 58
    o.append(line(60, 330, 940, 330, "c-axis"))
    o.append(t(282, 396, "Four-company total", "c-lab", "end"))
    o.append(t(x0, 400, "US$413bn in 2025  \u2192  US$695bn guided for 2026", "c-val"))
    o.append(t(x0, 421, "+68%, on a year that was itself an all-time record", "c-note"))
    return svg(W, H, "".join(o),
               "Capital expenditure guided for 2026 against 2025 actuals, by company")


# ───────────────────────────────────────────────────────────── 2 · the staircase

def fig_staircase():
    W, H = 1000, 470
    base, top = 372, 68
    lo, hi = 0, 1500
    py = lambda v: lin(v, lo, hi, base, top)
    o = [f'<defs>{hatch("hatchB")}</defs>']
    for v in range(0, 1501, 250):
        o.append(line(96, py(v), 940, py(v)))
        o.append(t(84, py(v) + 5, f"${v:,}" if v else "$0", "c-tick", "end"))
    bars = [(150, 226, "2024", "226", False), (340, 410, "2025", "410", False),
            (530, 700, "2026E", "700", True)]
    for x, v, lab, val, guided in bars:
        o.append(rect(x, py(v), 130, base - py(v), S1, ' opacity="0.22"' if guided else ""))
        if guided:
            o.append(rect(x, py(v), 130, base - py(v), "none",
                          f' stroke="{S1}" stroke-width="2" stroke-dasharray="6 5"'))
        o.append(t(x + 65, py(v) - 16, f"${val}bn", "c-val", "middle"))
        o.append(t(x + 65, 400, lab, "c-lab", "middle"))
    # 2027E: a range, not a point
    x = 720
    o.append(rect(x, py(1400), 130, py(920) - py(1400), "url(#hatchB)"))
    o.append(line(x, py(1100), x + 130, py(1100), "c-annot-rule", ' stroke-width="2.5"'))
    o.append(t(x + 65, py(1400) - 40, "$920bn\u2013$1.4tn", "c-val", "middle"))
    o.append(t(x + 65, py(1400) - 20, "base case ~$1.1tn", "c-note", "middle"))
    o.append(t(x + 65, 400, "2027E", "c-lab", "middle"))
    # growth multiples
    for xa, xb, mult in ((215, 405, "\u00d71.81"), (405, 595, "\u00d71.71"), (595, 785, "\u00d71.57")):
        o.append(t((xa + xb) / 2, 432, mult, "c-mult", "middle"))
    o.append(line(96, base, 940, base, "c-axis"))
    o.append(t(80, 40, "IN US$ BILLIONS  \u00b7  GOLDMAN SACHS BASELINE: US$7.6 TRILLION OF CUMULATIVE INVESTMENT, 2026\u20132031",
               "c-head"))
    return svg(W, H, "".join(o),
               "Aggregate hyperscaler capital expenditure, 2024 to 2027 estimate")


# ────────────────────────────────────────────────────────── 3 · capital intensity

def fig_intensity():
    W, H = 1000, 440
    xa, xb = 300, 700
    py = lambda v: lin(v, 0, 60, 362, 76)
    o = []
    o.append(t(60, 40, "CAPITAL EXPENDITURE AS A SHARE OF REVENUE", "c-head"))
    for v in range(0, 61, 20):
        o.append(line(112, py(v), xb + 46, py(v)))
        o.append(t(100, py(v) + 5, f"{v}%", "c-tick", "end"))
    o.append(line(xa, 66, xa, 374, "c-axis"))
    o.append(line(xb, 66, xb, 374, "c-axis"))
    o.append(t(xa, 400, "SOFTWARE ERA  \u00b7  FY2015", "c-head", "middle"))
    o.append(t(xb, 400, "2026 GUIDANCE", "c-head", "middle"))
    o.append(line(112, py(11), xb + 46, py(11), "c-dash"))

    series = [("Microsoft", 6, 57, None), ("Meta", 14, 55, (53, 57)), ("Alphabet", 13, 45, None)]
    for name, a, b, band in series:
        o.append(f'<path d="M{xa},{py(a):.1f} L{xb},{py(b):.1f}" fill="none" stroke="{S1}" '
                 f'stroke-width="2.5" stroke-linecap="round"/>')
    # labels, nudged apart so they never sit on top of each other
    def stack(items, gap, down=True):
        items = sorted(items, key=lambda i: i[0], reverse=not down)
        out, prev = [], None
        for yy, payload in items:
            if prev is not None:
                yy = max(yy, prev + gap) if down else min(yy, prev - gap)
            out.append((yy, payload))
            prev = yy
        return out

    left = stack([(py(a), (name, a, py(a))) for name, a, _, _ in series], 26, down=False)
    for yy, (name, a, truey) in left:
        o.append(t(xa - 18, yy + 5, f"{name} {a}%", "c-lab", "end"))
        if abs(yy - truey) > 2:
            o.append(line(xa - 14, yy, xa - 6, truey, "c-axis"))
        o.append(dot(xa, truey, 6, S1))
    right = stack([(py(b), (name, b, band, py(b), S1)) for name, _, b, band in series]
                  + [(py(28), ("Amazon", 28, None, py(28), CTX))], 44, down=True)
    for yy, (name, b, band, truey, colour) in right:
        if colour == S1:
            o.append(t(xb + 22, yy + 1, f"{band[0]}\u2013{band[1]}%" if band else f"{b}%", "c-val"))
            o.append(t(xb + 22, yy + 20, name, "c-note"))
        else:
            o.append(t(xb + 22, yy + 1, f"{name} {b}%", "c-note"))
            o.append(t(xb + 22, yy + 20, "mostly retail revenue", "c-note"))
        if abs(yy - truey) > 2:
            o.append(line(xb + 10, yy, xb + 4, truey, "c-axis"))
        if band:
            o.append(rect(xb - 2.5, py(band[1]), 5, py(band[0]) - py(band[1]), S1))
        o.append(dot(xb, truey, 7, colour, ' stroke="var(--bg)" stroke-width="2"'))
    o.append(t(xb + 22, py(11) + 19, "software-era mean \u2248 11%", "c-note"))
    return svg(W, H, "".join(o), "Capital expenditure as a share of revenue, 2015 against 2026")


# ───────────────────────────────────────────────────────── 4 · the order book

def fig_orderbook():
    W, H = 1000, 470
    x0, x1 = 310, 905
    lo, hi = 0, 600
    px = lambda v: lin(v, lo, hi, x0, x1)
    o = [f'<defs>{hatch("hatchD")}</defs>']
    o.append(swatch(310, 46, INK, "Tier 1 \u00b7 the owner is the customer"))
    o.append(swatch(600, 46, S1, "Tier 2 \u00b7 buyers who can clear the bill"))
    o.append(swatch(310, 74, "url(#hatchD)", "Tier 3 \u00b7 venture-stage ambition"))
    o.append(swatch(600, 74, CTX, "Context \u00b7 revenue, not backlog"))
    for v in range(0, 601, 100):
        o.append(line(px(v), 104, px(v), 400))
        o.append(t(px(v), 428, f"{v}" if v else "$0", "c-tick", "middle"))
    o.append(t(px(600) + 26, 428, "bn", "c-tick"))
    rows = [
        ("Oracle", "remaining performance obligations", 130,
         [(253, S1, ""), (300, "url(#hatchD)", "")], "US$553bn", "+325% year on year"),
        ("Amazon Web Services", "annualised revenue run-rate", 196,
         [(142, CTX, "")], "US$142bn", "capacity monetised on arrival"),
        ("CoreWeave", "revenue backlog", 262,
         [(21, S1, ""), (78.4, "url(#hatchD)", "")], "US$99.4bn", "against 3.5 GW contracted"),
        ("Microsoft", "Azure demand it cannot serve", 328,
         [(80, INK, "")], "US$80bn", "rationing compute from its own products"),
    ]
    for name, sub, y, segs, total, note in rows:
        o.append(t(292, y + 4, name, "c-lab", "end"))
        o.append(t(292, y + 24, sub, "c-note", "end"))
        cur = 0.0
        for v, fill, extra in segs:
            o.append(rect(px(cur), y - 16, px(cur + v) - px(cur), 38, fill, extra))
            cur += v
        o.append(rect(px(0), y - 16, px(cur) - px(0), 38, "none",
                      ' stroke="var(--line-2)" stroke-width="1"'))
        o.append(t(px(cur) + 16, y + 1, total, "c-val"))
        o.append(t(px(cur) + 16, y + 21, note, "c-note"))
    o.append(line(px(0), 400, px(600), 400, "c-axis"))
    o.append(t(310, 458, "Oracle: approximately US$300bn of the backlog is owed by OpenAI, "
                         "whose annualised revenue is US$25bn.", "c-note"))
    return svg(W, H, "".join(o), "Contracted and unserved demand, graded by who stands behind it")


# ──────────────────────────────────────────────────── 5 · what a gigawatt buys

def fig_gigawatt():
    W, H = 1000, 500
    o = [f'<defs>{arrowhead("ahE", "var(--line-2)")}</defs>']
    o.append(t(60, 44, "ONE GIGAWATT AT THE METER, PUE 1.25", "c-head"))
    bx0, bx1, by = 60, 940, 70
    split = bx0 + (bx1 - bx0) * 0.8
    o.append(rect(bx0, by, split - bx0, 56, S1))
    o.append(rect(split, by, bx1 - split, 56, CTX, ' opacity="0.55"'))
    o.append(t(bx0 + 22, by + 26, "800 MW", "c-inbar"))
    o.append(t(bx0 + 22, by + 45, "delivered to the chips", "c-inbar-sm"))
    o.append(t(split + 16, by + 26, "200 MW", "c-lab"))
    o.append(t(split + 16, by + 45, "cooling, conversion, distribution", "c-note"))
    cards = [
        (60, "1.5 kW", "of facility power per GPU",
         "1.2 kW of IT load per H100-class board,<tspan> </tspan>multiplied by a PUE of 1.25"),
        (353, "650\u2013700k", "H100-class GPUs per GW",
         "800 MW of IT load divided by<tspan> </tspan>1.5 kW at the meter"),
        (647, "2.5 million", "accelerators in one year",
         "the 3.9 GW Amazon energised<tspan> </tspan>across 2025, converted to chips"),
    ]
    for x, big, lab, note in cards:
        o.append(rect(x, 190, 293, 134, "var(--card)", ' stroke="var(--line)" stroke-width="1" rx="14"'))
        o.append(t(x + 24, 240, big, "c-big"))
        o.append(t(x + 24, 266, lab, "c-lab"))
        for i, ln in enumerate(note.split("<tspan> </tspan>")):
            o.append(t(x + 24, 294 + i * 18, ln, "c-note"))
    for x in (345, 639):
        o.append(line(x, 257, x + 14, 257, "c-axis", ' marker-end="url(#ahE)"'))
    o.append(line(60, 372, 940, 372, "c-axis"))
    o.append(t(60, 406, "AND IN ENERGY", "c-head"))
    steps = [("1 GW \u00d7 8,760 hours", "8.76 TWh a year"),
             ("Amazon's 3.9 GW, energised in 2025", "34 TWh a year"),
             ("Singapore, six million people", "58 TWh a year")]
    for i, (a, b) in enumerate(steps):
        x = 60 + i * 300
        o.append(t(x, 444, b, "c-mid"))
        o.append(t(x, 468, a, "c-note"))
    o.append(line(322, 438, 342, 438, "c-axis", ' marker-end="url(#ahE)"'))
    o.append(line(632, 414, 632, 476, "c-axis"))
    o.append(t(660, 424, "FOR COMPARISON", "c-head"))
    return svg(W, H, "".join(o), "Converting one gigawatt of facility power into chips and energy")


# ───────────────────────────────────────────────── 6 · capital in, contracted back

def fig_payback():
    W, H = 1000, 470
    base, lo, hi = 372, 0, 60
    py = lambda v: lin(v, lo, hi, base, 72)
    px0, px1 = 330, 930
    pxx = lambda yr: lin(yr, 0, 9, px0, px1)
    o = [f'<defs>{hatch("hatchF")}</defs>']
    for v in range(0, 61, 20):
        o.append(line(118, py(v), 930, py(v)))
        o.append(t(106, py(v) + 5, f"${v}bn" if v else "$0", "c-tick", "end"))
    # the capital stack
    o.append(rect(140, py(35), 108, base - py(35), S1))
    o.append(rect(140, py(50), 108, py(35) - py(50), "url(#hatchF)"))
    o.append(t(194, py(17.5) + 6, "chips", "c-inbar", "middle"))
    o.append(t(194, py(17.5) + 25, "US$35bn", "c-inbar-sm", "middle"))
    o.append(t(194, py(42.5) - 2, "shell, land, power", "c-lab", "middle"))
    o.append(t(194, py(42.5) + 17, "US$10\u201315bn", "c-note", "middle"))
    o.append(t(194, 400, "CAPITAL IN, PER GW", "c-head", "middle"))
    o.append(t(194, 424, "chips last 5\u20136 years; the shell lasts 30", "c-note", "middle"))
    # payback curves
    o.append(rect(pxx(5), 72, pxx(6) - pxx(5), base - 72, CTX, ' opacity="0.16"'))
    o.append(t(pxx(5.5), 64, "chip accounting life", "c-note", "middle"))
    o.append(line(px0, py(50), px1, py(50), "c-dash"))
    o.append(t(px1, py(50) - 12, "US$50bn of capital to recover", "c-note", "end"))
    for yr in range(0, 10):
        o.append(t(pxx(yr), 398, f"{yr}", "c-tick", "middle"))
    o.append(t(pxx(4.5), 424, "YEARS FROM ENERGISATION", "c-head", "middle"))
    for rate, colour, name, cross in ((8.0, S1, "US$8bn a year \u00b7 realistic utilisation", 6.25),
                                      (5.75, S2, "US$25\u201330bn per contracted GW, spread over five years", 8.7)):
        pts = [(pxx(yr), py(min(rate * yr, 60))) for yr in range(0, 10) if rate * yr <= 60]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2.5" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(dot(pxx(cross), py(50), 7, colour, ' stroke="var(--bg)" stroke-width="2"'))
        o.append(t(pxx(cross) - 14, py(50) + (52 if rate < 8 else 30),
                   f"breaks even at {cross:g} years", "c-val", "end"))
    o.append(swatch(px0, 448, S1, "US$8bn a year, realistic utilisation"))
    o.append(swatch(px0 + 350, 448, S2, "US$5.5\u20136bn a year, contracted"))
    o.append(line(118, base, 930, base, "c-axis"))
    return svg(W, H, "".join(o), "Capital per gigawatt against the cash a gigawatt returns")


# ─────────────────────────────────────────────────────── 7 · 86 GW, 4 GW of it firm

def fig_firmpower():
    W, H = 1000, 430
    x0, x1 = 70, 930
    px = lambda gw: lin(gw, 0, 86, x0, x1)
    o = [f'<defs>{arrowhead("ahG", INK)}</defs>']
    o.append(t(70, 44, "UTILITY-SCALE CAPACITY THE UNITED STATES ADDS IN 2026", "c-head"))
    segs = [("Solar", 43.9, "51%", CTX, 0.5), ("Battery storage", 24.1, "28%", CTX, 0.34),
            ("Wind", 12.0, "14%", CTX, 0.22), ("Other", 2.1, "", CTX, 0.14),
            ("Gas, net", 3.9, "", S1, 1.0)]
    cur, y = 0.0, 76
    for name, gw, share, fill, op in segs:
        o.append(rect(px(cur), y, px(cur + gw) - px(cur), 60, fill, f' opacity="{op}"'))
        if gw > 8:
            o.append(t(px(cur) + 16, y + 30, name, "c-inbar-dark"))
            o.append(t(px(cur) + 16, y + 50, f"{gw:g} GW \u00b7 {share}", "c-inbar-sm-dark"))
        cur += gw
    o.append(rect(px(0), y, px(cur) - px(0), 60, "none", ' stroke="var(--line-2)" stroke-width="1"'))
    o.append(t(px(86) + 14, y + 36, "86 GW", "c-val"))
    # callouts for the thin slices
    o.append(line(px(81), 150, px(81), 186, "c-axis"))
    o.append(t(px(81) - 6, 204, "Gas, net: under 4 GW", "c-lab", "end"))
    o.append(t(px(81) - 6, 224, "New nuclear in 2026: zero", "c-note", "end"))
    o.append(line(px(78.1), 150, px(78.1), 170, "c-axis"))
    o.append(t(px(78.1) - 6, 170, "Other 2.1 GW", "c-note", "end"))
    # the load that needs firm power
    y2 = 268
    o.append(t(70, y2 - 18, "NEW AI LOAD IN THE SAME YEAR, WANTING POWER AT 90%+ UPTIME", "c-head"))
    o.append(rect(px(0), y2, px(14) - px(0), 60, S1, ' opacity="0.22"'))
    o.append(rect(px(0), y2, px(14) - px(0), 60, "none",
                  f' stroke="{S1}" stroke-width="2"'))
    o.append(t(px(14) + 14, y2 + 30, "14 GW", "c-val"))
    o.append(t(px(14) + 14, y2 + 50, "123 TWh a year \u2014 more electricity than the Netherlands uses",
               "c-note"))
    o.append(line(px(3.9), y2 + 78, px(3.9), 364, "c-annot-rule"))
    o.append(line(px(3.9), 364, px(14), 364, "c-annot-rule", ' marker-start="url(#ahG)" marker-end="url(#ahG)"'))
    o.append(t(px(14) + 18, 370, "roughly three times more firm power than the grid is adding",
               "c-lab"))
    o.append(t(70, 418, "Solar runs at a 25% capacity factor; a training cluster wants 90%+ uptime. "
                        "Storage shifts power, it does not add energy.", "c-note"))
    return svg(W, H, "".join(o), "US capacity additions in 2026 against new AI load needing firm power")


# ──────────────────────────────────────────────────────────────── 8 · Oracle

def fig_oracle():
    W, H = 1000, 380
    o = [f'<defs>{hatch("hatchH")}</defs>']
    o.append(t(60, 36, "RECORD DEMAND ON ONE AXIS, RECORD DEFAULT INSURANCE ON THE OTHER", "c-head"))
    panels = [
        (60, "REMAINING PERFORMANCE OBLIGATIONS", "US$553bn", "+325% in a year",
         ["signed contracts under ASC 606,", "not pipeline or management hope"]),
        (370, "FREE CASH FLOW, FY2026", "\u2212US$24.7bn", "US$45\u201350bn raised to fund it",
         ["project loans: US$18bn in New Mexico,", "US$38bn across Texas and Wisconsin"]),
        (680, "FIVE-YEAR CREDIT DEFAULT SWAP", "198bp", "the highest on record for Oracle",
         ["S&amp;P cut Oracle to BBB\u2212 in July 2026"]),
    ]
    for x, head, big, mid, notes in panels:
        o.append(line(x, 58, x + 260, 58, "c-rule-strong"))
        o.append(t(x, 86, head, "c-head"))
        o.append(t(x, 138, big, "c-big"))
        o.append(t(x, 166, mid, "c-lab"))
        for i, n in enumerate(notes):
            o.append(t(x, 192 + i * 19, n, "c-note"))

    # 1 · obligations, both years on one baseline
    base, top = 318, 250
    for i, (lab, v, fill) in enumerate((("FY2025, implied", 130, CTX), ("FY2026", 553, S1))):
        h = (base - top) * v / 553
        o.append(rect(60 + i * 72, base - h, 56, h, fill, ' opacity="0.5"' if v == 130 else ""))
        o.append(t(60 + i * 72, 338, lab, "c-note"))
    o.append(line(60, base, 320, base, "c-axis"))

    # 2 · cash out, hanging below the line
    o.append(line(370, 262, 630, 262, "c-axis"))
    o.append(t(370, 256, "0", "c-tick"))
    o.append(rect(370, 262, 150, 52, "url(#hatchH)"))
    o.append(t(370, 338, "cash out while the buildings go up", "c-note"))

    # 3 · the swap, on a 0–200bp track
    o.append(rect(680, 276, 200, 14, CTX, ' opacity="0.25"'))
    o.append(rect(680, 276, 198, 14, S2))
    o.append(t(680, 310, "0", "c-tick"))
    o.append(t(880, 310, "200bp", "c-tick", "end"))
    o.append(t(680, 338, "insurance against the counterparty, not the builder", "c-note"))
    return svg(W, H, "".join(o), "Oracle: bookings, cash flow and credit default swaps")


# ───────────────────────────────────────────── 9 · OpenAI revenue against commitments

def fig_openai():
    import math
    W, H = 1000, 450
    x0, x1 = 330, 930
    lo, hi = 1.0, 2000.0
    px = lambda v: lin(math.log10(max(v, lo)), math.log10(lo), math.log10(hi), x0, x1)
    o = [f'<defs>{hatch("hatchI")}</defs>']
    o.append(t(60, 40, "OPENAI: WHAT IT EARNS AGAINST WHAT IT HAS COMMITTED TO", "c-head"))
    o.append(t(930, 40, "LOG SCALE", "c-head", "end"))
    for v in (1, 10, 100, 1000):
        o.append(line(px(v), 66, px(v), 318))
        o.append(t(px(v), 344, f"${v:,}bn", "c-tick", "middle"))
    rows = [
        ("Revenue, 2024", 3.7, S1, "US$3.7bn"),
        ("Revenue, 2025", 13.1, S1, "US$13.1bn"),
        ("Annualised revenue, 2026", 25.0, S1, "US$25bn"),
        ("Committed to Oracle alone", 300.0, CTX, "\u2248US$300bn"),
        ("Infrastructure commitments reported", 1400.0, CTX, "\u2248US$1.4tn"),
    ]
    y = 96
    for name, v, fill, lab in rows:
        o.append(t(312, y + 5, name, "c-lab", "end"))
        o.append(rect(x0, y - 15, px(v) - x0, 32, fill, ' opacity="0.5"' if fill == CTX else ""))
        o.append(t(px(v) + 14, y + 6, lab, "c-val"))
        y += 46
    o.append(line(x0, 318, x1, 318, "c-axis"))
    o.append(rect(x0, 366, px(207) - x0, 26, "url(#hatchI)"))
    o.append(t(312, 384, "The gap", "c-lab", "end"))
    o.append(t(x0, 420, "HSBC-modelled funding gap: US$207bn, on generous assumptions", "c-note"))
    return svg(W, H, "".join(o), "OpenAI revenue against its reported infrastructure commitments")


# ──────────────────────────────────────────────────────── 10 · the circular chain

def fig_circular():
    W, H = 1000, 450
    bw, bh = 252, 78
    o = [f'<defs>{arrowhead("ahJ", "var(--line-2)")}</defs>']
    o.append(t(60, 34, "EVERY LINK IS RATIONAL. THE CHAIN NEEDS THE CAPITAL MARKETS TO KEEP THE FAITH.",
               "c-head"))
    nodes = {
        "cm": (160, 124, "Capital markets", "equity and debt investors"),
        "oai": (500, 124, "OpenAI", "US$25bn annualised revenue"),
        "orcl": (840, 124, "Oracle", "US$553bn backlog, rated BBB\u2212"),
        "nvda": (670, 338, "Nvidia", "up to US$100bn pledged into OpenAI"),
        "crwv": (330, 338, "CoreWeave", "US$24.9bn debt, US$99.4bn backlog"),
    }

    def edge(a, b, pad=14):
        import math
        x1, y1, _, _ = nodes[a]
        x2, y2, _, _ = nodes[b]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy) or 1
        ux, uy = dx / d, dy / d
        # leave the boxes at their edge rather than their centre
        def clip(x, y, sx, sy):
            tx = (bw / 2 + pad) / abs(sx) if sx else 1e9
            ty = (bh / 2 + pad) / abs(sy) if sy else 1e9
            k = min(tx, ty)
            return x + sx * k, y + sy * k
        sx, sy = clip(x1, y1, ux, uy)
        ex, ey = clip(x2, y2, -ux, -uy)
        return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
                f'stroke="var(--line-2)" stroke-width="1.8" marker-end="url(#ahJ)"/>')

    for a, b in (("cm", "oai"), ("oai", "orcl"), ("orcl", "nvda"), ("nvda", "crwv"), ("crwv", "cm")):
        o.append(edge(a, b))
    o.append(t(330, 72, "equity", "c-note", "middle"))
    o.append(t(670, 72, "\u2248US$300bn of contracts", "c-note", "middle"))
    o.append(t(500, 404, "equity, chips, a capacity backstop", "c-note", "middle"))
    o.append(t(905, 214, "chips, bought", "c-note", "middle"))
    o.append(t(905, 233, "with borrowed money", "c-note", "middle"))
    o.append(t(96, 214, "US$92bn of partner debt", "c-note", "middle"))
    o.append(t(96, 233, "across the ecosystem", "c-note", "middle"))
    o.append(t(500, 222, "The backlog lifts both stocks.", "c-mid", "middle"))
    o.append(t(500, 248, "Higher stocks raise more capital.", "c-mid", "middle"))

    for x, yy, name, sub in nodes.values():
        o.append(rect(x - bw / 2, yy - bh / 2, bw, bh, "var(--card)",
                      ' stroke="var(--line-2)" stroke-width="1" rx="12"'))
        o.append(t(x, yy - 6, name, "c-node", "middle"))
        o.append(t(x, yy + 18, sub, "c-note", "middle"))
    return svg(W, H, "".join(o),
               "How capital circulates between the builders, the lenders and the chipmaker")


# ──────────────────────────────────────────────────── 11 · four network buildouts

def fig_buildouts():
    W, H = 1000, 420
    x0, x1 = 236, 666
    lo, hi = 1830, 2050
    px = lambda yr: lin(yr, lo, hi, x0, x1)
    o = [f'<defs>{arrowhead("ahK", S1)}{hatch("hatchK")}</defs>']
    o.append(t(60, 36, "THE FOURTH GREAT NETWORK BUILDOUT", "c-head"))
    o.append(t(706, 76, "THE INSTRUMENT IT FORCED", "c-head"))
    for yr in range(1850, 2051, 50):
        o.append(line(px(yr), 86, px(yr), 318))
        o.append(t(px(yr), 344, str(yr), "c-tick", "middle"))
    rows = [
        ("Railroads", 1830, 1900, None, "Depreciation", CTX, 0.5),
        ("Electrification", 1880, 1940, None, "The rate base", CTX, 0.5),
        ("Fibre", 1996, 2001, None, "The write-down", CTX, 0.5),
        ("AI compute", 2024, 2032, 2050, "Not named yet", S1, 1.0),
    ]
    y = 110
    for name, a, b, openend, instrument, fill, op in rows:
        o.append(t(220, y + 6, name, "c-lab", "end"))
        o.append(rect(px(a), y - 17, max(px(b) - px(a), 4), 34, fill, f' opacity="{op}"'))
        if openend:
            o.append(rect(px(b), y - 17, px(openend) - px(b), 34, "url(#hatchK)"))
            o.append(line(px(2046), y, px(2052), y, "c-axis", ' marker-end="url(#ahK)"'))
        o.append(t(706, y + 6, instrument, "c-lab" if fill == CTX else "c-annot"))
        y += 56
    o.append(line(x0, 318, x1, 318, "c-axis"))
    o.append(line(690, 86, 690, 318, "c-axis"))
    o.append(t(60, 386, "Each consumed a scandalous share of national capital. Each was called a "
                        "bubble mid-construction \u2014 sometimes correctly as", "c-note"))
    o.append(t(60, 405, "measured by the builders' equity, never correctly as measured by the "
                        "infrastructure's use. Periods are indicative.", "c-note"))
    return svg(W, H, "".join(o),
               "Four network buildouts of the industrial era, and the accounting each forced")
