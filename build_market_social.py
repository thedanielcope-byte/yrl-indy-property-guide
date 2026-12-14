#!/usr/bin/env python3
"""Generate branded market-report graphics for the overall MIBOR region + each of
the 17 counties, from real MIBOR monthly figures ("Cover Photo" design, Dec 2026).

Data is transcribed from the MIBOR Market Insights PDF (source, with attribution
on every graphic). Per region it renders:
  - square 1080x1080      assets/img/market-reports/<period>/<slug>.png
  - banner 1600x600       assets/img/market-reports/<period>/<slug>-banner.png
  - Google Business card  assets/img/market-reports/<period>/gbp-<month>-<year>/<slug>-gbp.png (no phone)
  - 1-page letter PDF     assets/pdf/market-reports/latest/<slug>.pdf
then mirrors squares + banners to assets/img/market-reports/latest/.

Photo: assets/img/market-reports/photos/<slug>.jpg if it exists (landscape, 1600px+),
otherwise assets/img/heroes/home.jpg.

    python3 build_market_social.py
"""
import os, base64, subprocess, shutil, html as H

ROOT = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SCRATCH = __import__("tempfile").mkdtemp(prefix="ms_")
PERIOD = "2026-11"
MONTH = "November 2026"
MON = MONTH.split()[0]
OUTDIR = os.path.join(ROOT, "assets/img/market-reports", PERIOD)

# region slug -> (display label, median$, median YoY%, closed sales, sales YoY%,
#                 median days on market, prior-year DOM, months supply)
DATA = {
 "central-indiana": ("Central Indiana · 17 Counties", 305000, -2.4, 2015, -8.2, "37", "27", 3.5),
 "bartholomew-county": ("Bartholomew County, IN", 265000, 2.3, 74, 1.4, "22", "35", 3.1),
 "boone-county":       ("Boone County, IN", 392586, -1.2, 84, -23.6, "29", "19", 3.0),
 "brown-county":       ("Brown County, IN", 389000, -2.0, 15, 7.1, "46", "71", 5.3),
 "decatur-county":     ("Decatur County, IN", 185000, -18.7, 21, 31.3, "9.5", "13.5", 2.4),
 "hamilton-county":    ("Hamilton County, IN", 481500, 1.4, 356, -20.0, "36", "24.5", 2.7),
 "hancock-county":     ("Hancock County, IN", 344990, -1.4, 101, -25.7, "44", "38", 3.2),
 "hendricks-county":   ("Hendricks County, IN", 347695, -4.2, 161, -11.1, "42", "27", 3.7),
 "jackson-county":     ("Jackson County, IN", 198500, -15.5, 30, 36.4, "47", "14.5", 3.6),
 "jennings-county":    ("Jennings County, IN", 196250, -10.0, 10, -16.7, "15", "40.5", 6.3),
 "johnson-county":     ("Johnson County, IN", 315000, 6.2, 146, -15.1, "37", "32", 3.9),
 "madison-county":     ("Madison County, IN", 212450, 3.0, 120, 3.5, "35", "20", 3.4),
 "marion-county":      ("Marion County · Indianapolis", 250000, 1.5, 704, -4.1, "38", "27", 4.0),
 "montgomery-county":  ("Montgomery County, IN", 235000, 11.9, 44, 33.3, "20", "20", 1.9),
 "morgan-county":      ("Morgan County, IN", 296222, -6.2, 64, -1.5, "36.5", "40", 3.4),
 "parke-county":       ("Parke County, IN", 389000, 53.8, 5, 0.0, "15", "20", 8.6),
 "putnam-county":      ("Putnam County, IN", 264000, 3.5, 35, 45.8, "56", "26.5", 3.1),
 "shelby-county":      ("Shelby County, IN", 225000, -16.6, 45, 21.6, "47", "42.5", 3.1),
}


from string import Template

def money(n):  return "${:,}".format(n)
def pct(v):    return ("%.1f" % abs(v)).rstrip("0").rstrip(".")
def vs_last(yoy):
    if yoy > 0.5:  return "Up %s%% from last %s" % (pct(yoy), MON)
    if yoy < -0.5: return "Down %s%% from last %s" % (pct(yoy), MON)
    return "About flat vs. last %s" % MON
def vs_year(yoy):
    if yoy > 0.5:  return "Up %s%% vs. last year" % pct(yoy)
    if yoy < -0.5: return "Down %s%% vs. last year" % pct(yoy)
    return "Flat vs. last year"
def dom_sub(cur, prior):
    fc, fp = float(cur), float(prior)
    if fc > fp:  return "Up from %s last year" % prior
    if fc < fp:  return "Down from %s last year" % prior
    return "Same as last year"
def condition(m):
    if m < 3:   return "Seller-leaning"
    if m < 5:   return "Moving toward balance"
    if m <= 7:  return "Balanced"
    return "Buyer-leaning"
def region_name(label):
    return label.split(",")[0].split("·")[0].strip()

# line under the region name: the main towns (all from county_towns.json)
SUBS = {
    "central-indiana":    "17-county MIBOR region",
    "bartholomew-county": "Columbus · Hope",
    "boone-county":       "Zionsville · Lebanon · Whitestown",
    "brown-county":       "Nashville",
    "decatur-county":     "Greensburg · Westport",
    "hamilton-county":    "Carmel · Fishers · Westfield · Noblesville",
    "hancock-county":     "Greenfield · McCordsville · Fortville · New Palestine",
    "hendricks-county":   "Avon · Brownsburg · Plainfield · Danville",
    "jackson-county":     "Seymour · Brownstown",
    "jennings-county":    "North Vernon · Vernon",
    "johnson-county":     "Greenwood · Franklin · Whiteland · Bargersville",
    "madison-county":     "Anderson · Pendleton · Elwood · Alexandria",
    "marion-county":      "Indianapolis · Lawrence · Beech Grove · Speedway",
    "montgomery-county":  "Crawfordsville",
    "morgan-county":      "Mooresville · Martinsville",
    "parke-county":       "Rockville",
    "putnam-county":      "Greencastle · Cloverdale",
    "shelby-county":      "Shelbyville · Morristown",
}

def takeaway(name, med, med_yoy, sales, dom, months):
    if med_yoy > 0.5:    t = "up %s%% from a year earlier" % pct(med_yoy)
    elif med_yoy < -0.5: t = "down %s%% from a year earlier" % pct(med_yoy)
    else:                t = "about flat from a year earlier"
    cond = {"Seller-leaning": "a seller-leaning market, with inventory still tight",
            "Moving toward balance": "moving toward a balanced market",
            "Balanced": "a balanced market",
            "Buyer-leaning": "a buyer-leaning market"}[condition(months)]
    out = ("In %s, the median single-family home sold for %s in %s, %s, after a median of %s days "
           "on the market. At %.1f months of supply, it is %s." % (name, money(med), MON, t, dom, months, cond))
    if sales < 30:
        out += (" With only %d sales this month, the median can swing a lot from month to month, "
                "so read the trend over several months." % sales)
    return out

def b64(path): return base64.b64encode(open(path, "rb").read()).decode()
LOGO = "data:image/png;base64," + b64(os.path.join(ROOT, "assets/img/yrl-logo.png"))
PHOTO_DIR = os.path.join(ROOT, "assets/img/market-reports/photos")
DEFAULT_PHOTO = os.path.join(ROOT, "assets/img/heroes/home.jpg")
def photo_for(slug):
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = os.path.join(PHOTO_DIR, "%s.%s" % (slug, ext))
        if os.path.exists(p):
            mime = "jpeg" if ext in ("jpg", "jpeg") else ext
            return "data:image/%s;base64,%s" % (mime, b64(p))
    return "data:image/jpeg;base64," + b64(DEFAULT_PHOTO)

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800;900'
         '&family=Libre+Franklin:wght@400;500;600;700;800&display=swap">')

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--red:#c03926;--ink:#1c1715;--gray:#6e6e70;--line:#e4d9cf}
body{width:${W}px;height:${H}px;overflow:hidden;background:#fff;color:var(--ink);font-family:"Libre Franklin",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.num{font-variant-numeric:lining-nums tabular-nums}
.caps{text-transform:uppercase;letter-spacing:.14em;font-weight:800}
.photo{position:absolute;background:url(${photo}) center 58%/cover no-repeat}
.photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,12,10,.28) 0%,rgba(18,12,10,0) 26%,rgba(18,12,10,.12) 52%,rgba(18,12,10,.82) 100%)}
.plate{position:absolute;z-index:2;background:#fff;border-radius:0 0 18px 18px;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.plate img{display:block}
.tag{position:absolute;z-index:2;background:var(--red);color:#fff;border-radius:999px}
.over{position:absolute;z-index:2;color:#fff}
.over .eb{opacity:.92}
.over h1{font-family:"Playfair Display",Georgia,serif;font-weight:900;line-height:.98;letter-spacing:-.015em;white-space:nowrap}
.over .sub{font-weight:600;opacity:.9}
.price{display:flex;align-items:baseline;flex-wrap:wrap}
.price .v{font-family:"Playfair Display",Georgia,serif;font-weight:800}
.price .d{font-weight:700;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.38);border-radius:999px}
.panel{position:absolute;display:flex;flex-direction:column}
.cols{display:grid;grid-template-columns:repeat(3,1fr)}
.col{border-left:2px solid var(--line)}
.col:first-child{border-left:0;padding-left:0 !important}
.col .l{color:var(--gray)}
.col .v{font-family:"Playfair Display",Georgia,serif;font-weight:800;line-height:1.05}
.col .d{color:var(--gray);font-weight:600}
.bottom{display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid var(--ink)}
.bottom .c{font-weight:800;color:var(--red)}
.bottom .s{color:var(--gray);font-weight:600}
.bottom .m{color:var(--gray);font-weight:600;text-align:right;line-height:1.5}
.bottom .m b{color:var(--ink)}
"""

def cols(lab, val, sub, pad, fl, fv, mv, fd):
    return "".join(
        '<div class="col" style="padding-left:%dpx"><div class="l caps" style="font-size:%dpx">%s</div>'
        '<div class="v num" style="font-size:%dpx;margin:%s">%s</div><div class="d" style="font-size:%dpx">%s</div></div>'
        % (pad, fl, l, fv, mv, v, fd, d) for l, v, d in zip(lab, val, sub))

SQUARE = """
<div class="photo" style="left:0;top:0;width:1080px;height:700px"></div>
<div class="plate" style="left:56px;top:0;padding:22px 26px 18px"><img src="${logo}" style="height:54px"></div>
<div class="tag caps" style="right:56px;top:34px;padding:12px 20px;font-size:15px">Market report &middot; ${month}</div>
<div class="over" style="left:56px;right:56px;bottom:420px">
 <div class="eb caps" style="font-size:16px">${sub}</div>
 <h1 style="font-size:${h1}px;margin-top:10px">${name}</h1>
 <div class="price" style="gap:18px;margin-top:20px"><span class="sub" style="font-size:20px">Median sale price</span><span class="v num" style="font-size:62px">${median}</span><span class="d" style="font-size:17px;padding:8px 16px">${med_short}</span></div>
</div>
<div class="panel" style="left:56px;right:56px;top:700px;bottom:0;padding-top:50px">
 <div class="cols">${cols}</div>
 <div class="bottom" style="margin-top:auto;margin-bottom:44px;padding-top:20px">
  <div><div class="c" style="font-size:23px">Full report &rarr; yourrealtylink.com</div><div class="s" style="font-size:14px;margin-top:6px">Single-family homes &middot; Source: MIBOR REALTOR&reg; Association</div></div>
  <div class="m" style="font-size:15px"><b>Janet Giles-Schultz</b>, Principal Broker<br>Your Realty Link &middot; 317-997-7404</div>
 </div>
</div>"""

GBP = """
<div class="photo" style="left:0;top:0;width:1200px;height:560px"></div>
<div class="plate" style="left:56px;top:0;padding:18px 22px 16px"><img src="${logo}" style="height:48px"></div>
<div class="tag caps" style="right:56px;top:30px;padding:11px 18px;font-size:14px">Market report &middot; ${month}</div>
<div class="over" style="left:56px;right:56px;bottom:380px">
 <div class="eb caps" style="font-size:15px">${sub}</div>
 <h1 style="font-size:${h1}px;margin-top:8px">${name}</h1>
 <div class="price" style="gap:16px;margin-top:16px"><span class="sub" style="font-size:19px">Median sale price</span><span class="v num" style="font-size:56px">${median}</span><span class="d" style="font-size:16px;padding:7px 14px">${med_short}</span></div>
</div>
<div class="panel" style="left:56px;right:56px;top:560px;bottom:0;padding-top:40px">
 <div class="cols">${cols}</div>
 <div class="bottom" style="margin-top:auto;margin-bottom:36px;padding-top:16px">
  <div><div class="c" style="font-size:21px">Full report &rarr; yourrealtylink.com</div><div class="s" style="font-size:13px;margin-top:5px">Single-family homes &middot; Source: MIBOR REALTOR&reg; Association</div></div>
  <div class="m" style="font-size:14px"><b>Janet Giles-Schultz</b>, Principal Broker<br>Your Realty Link</div>
 </div>
</div>"""

BANNER = """
<div class="photo" style="left:0;top:0;width:760px;height:600px"></div>
<div class="plate" style="left:48px;top:0;padding:16px 20px 14px"><img src="${logo}" style="height:46px"></div>
<div class="over" style="left:48px;right:60px;bottom:46px">
 <div class="eb caps" style="font-size:14px">Market report &middot; ${month}</div>
 <h1 style="font-size:${h1}px;margin-top:8px">${name}</h1>
 <div class="price" style="gap:14px;margin-top:14px"><span class="v num" style="font-size:52px">${median}</span><span class="d" style="font-size:15px;padding:6px 13px">${med_short}</span></div>
 <div class="sub" style="font-size:15px;margin-top:6px">Median sale price &middot; ${sub}</div>
</div>
<div class="panel" style="left:820px;right:56px;top:0;bottom:0;padding:46px 0">
 <div class="cols" style="margin:auto 0">${cols}</div>
 <div class="bottom" style="padding-top:16px">
  <div><div class="c" style="font-size:19px">Full report &rarr; yourrealtylink.com</div><div class="s" style="font-size:12px;margin-top:5px">Single-family homes &middot; Source: MIBOR REALTOR&reg; Association</div></div>
  <div class="m" style="font-size:13px"><b>Janet Giles-Schultz</b>, Principal Broker<br>Your Realty Link &middot; 317-997-7404</div>
 </div>
</div>"""

PDF_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
@page{size:letter;margin:0}
:root{--red:#c03926;--ink:#1c1715;--gray:#6e6e70;--line:#e4d9cf}
body{width:816px;height:1056px;background:#fff;color:var(--ink);font-family:"Libre Franklin",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.caps{text-transform:uppercase;letter-spacing:.14em;font-weight:800}
.pf{font-family:"Playfair Display",Georgia,serif}
.pg{position:relative;width:816px;height:1056px;padding:54px 60px 48px;display:flex;flex-direction:column;overflow:hidden}
.hd{display:flex;justify-content:space-between;align-items:center;padding-bottom:16px;border-bottom:2px solid var(--ink)}
.hd img{height:48px}
.hd .m{text-align:right;font-size:12px;line-height:1.5}
.hero{position:relative;margin:28px -60px 0;height:300px;background:url(${photo}) center 58%/cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,12,10,0) 30%,rgba(18,12,10,.8) 100%)}
.hero .t{position:absolute;z-index:2;left:60px;right:60px;bottom:28px;color:#fff}
h2{font-family:"Playfair Display",Georgia,serif;font-weight:900;font-size:21px;margin:28px 0 12px}
table{width:100%;border-collapse:collapse;font-size:14px}
th{text-align:left;font-size:11px;color:var(--gray);text-transform:uppercase;letter-spacing:.12em;font-weight:800;padding:0 0 10px;border-bottom:1.5px solid var(--ink)}
th:not(:first-child),td:not(:first-child){text-align:right}
td{padding:12px 0;border-bottom:1px solid var(--line);font-weight:600}
td.v{font-family:"Playfair Display",Georgia,serif;font-weight:800;font-size:19px}
.take{font-size:14.5px;line-height:1.7;color:#3a322d}
.cta{margin-top:auto;border-radius:14px;padding:20px 24px;display:flex;justify-content:space-between;align-items:center;gap:24px;background:var(--ink);color:#fff}
.cta .t{font-size:13.5px;line-height:1.55}
.cta .t b{font-size:17px;display:block;margin-bottom:2px}
.cta .btn{white-space:nowrap;font-weight:800;font-size:13px;padding:12px 18px;border-radius:999px;background:var(--red);color:#fff}
.src{font-size:11px;color:var(--gray);margin-top:14px;font-weight:600}
"""

PDF_BODY = """<div class="pg">
 <div class="hd"><img src="${logo}"><div class="m"><div class="caps" style="color:var(--red)">${month}</div><div class="caps" style="color:var(--gray);letter-spacing:.06em">Market report</div></div></div>
 <div class="hero"><div class="t">
  <div class="caps" style="font-size:12px;opacity:.92">${sub}</div>
  <div class="pf" style="font-weight:900;font-size:62px;line-height:1;margin-top:6px;white-space:nowrap">${name}</div>
  <div style="display:flex;gap:14px;align-items:baseline;margin-top:12px"><span style="font-size:14px;font-weight:600;opacity:.9">Median sale price</span><span class="pf" style="font-weight:800;font-size:38px">${median}</span><span style="font-size:13px;font-weight:700;border:1px solid rgba(255,255,255,.4);background:rgba(255,255,255,.15);border-radius:999px;padding:5px 12px">${med_short}</span></div>
 </div></div>
 <h2>The numbers</h2>
 <table><thead><tr><th>Single-family homes</th><th>${month}</th><th>Change</th></tr></thead><tbody>
  <tr><td>Median sale price</td><td class="v">${median}</td><td>${med_long}</td></tr>
  <tr><td>Homes sold</td><td class="v">${sales}</td><td>${sales_long}</td></tr>
  <tr><td>Median days on market</td><td class="v">${dom}</td><td>${dom_line}</td></tr>
  <tr><td>Months of supply</td><td class="v">${months}</td><td>${condition}</td></tr>
 </tbody></table>
 <h2>What it means</h2>
 <p class="take">${take}</p>
 <div class="cta"><div class="t"><b>Want your home&rsquo;s value, not an area average?</b>Janet Giles-Schultz, Principal Broker &middot; Your Realty Link &middot; 317-997-7404</div><div class="btn">yourrealtylink.com/services/free-home-valuation</div></div>
 <div class="src">Source: MIBOR REALTOR&reg; Association, single-family homes, ${month}. Figures are for the area shown, not any single neighborhood.</div>
</div>"""

def fit(name, base, max_chars):
    # shrink very long region names so they stay on one line
    return base if len(name) <= max_chars else int(base * max_chars / len(name))

def page(css, body, W, H, photo):
    return ("<!doctype html><meta charset='utf-8'>" + FONTS + "<style>" +
            Template(css).substitute(W=W, H=H, photo=photo) + "</style>" + body)

PNGQUANT = shutil.which("pngquant")
def compress(path):
    # photo PNGs straight from Chrome are ~1.2 MB; quantize to ~0.4 MB (squares are embedded site-wide)
    if not os.path.exists(path):
        return
    if PNGQUANT:
        subprocess.run([PNGQUANT, "--quality", "65-90", "--speed", "1", "--strip", "--force",
                        "--output", path, path], capture_output=True)
        return
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB")
        im.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                    dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)
    except Exception:
        pass  # no compressor available: keep the full-size PNG

def shot(html, W, H, out, tag):
    hp = os.path.join(SCRATCH, "%s.html" % tag)
    open(hp, "w", encoding="utf-8").write(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=%d,%d" % (W, H),
                    "--virtual-time-budget=4000", "--screenshot=" + out, "file://" + hp],
                   capture_output=True)
    compress(out)

def fields(slug, row):
    label, med, med_yoy, sales, sales_yoy, dom, dom_prior, months = row
    name = region_name(label)
    return dict(logo=LOGO, month=MONTH, name=H.escape(name), sub=H.escape(SUBS.get(slug, "")),
                median=money(med), med_short=vs_year(med_yoy), med_long=vs_last(med_yoy),
                sales="{:,}".format(sales), sales_long=vs_last(sales_yoy),
                dom=dom, dom_line=dom_sub(dom, dom_prior), months="%.1f" % months,
                condition=condition(months),
                take=H.escape(takeaway(name, med, med_yoy, sales, dom, months))), name

LABELS = ("Homes sold", "Days on market", "Months of supply")
def stat_vals(f): return (f["sales"], f["dom"], f["months"])
def stat_subs(row, f): return (vs_year(row[4]), f["dom_line"], f["condition"])

# MARKET_GBP_ONLY=1 re-renders just the Google Business Profile cards (skips squares/banners/PDFs)
GBP_ONLY = bool(os.environ.get("MARKET_GBP_ONLY"))
PDFDIR = os.path.join(ROOT, "assets/pdf/market-reports", "latest")   # not linked from any page yet
GBPDIR = os.path.join(OUTDIR, "gbp-%s-%s" % (MON.lower(), MONTH.split()[1]))
for d in (OUTDIR, PDFDIR, GBPDIR):
    os.makedirs(d, exist_ok=True)

ok = gok = 0
for slug, row in DATA.items():
    f, name = fields(slug, row)
    photo = photo_for(slug)
    if not GBP_ONLY:
        sq = dict(f, h1=fit(name, 104, 16), cols=cols(LABELS, stat_vals(f), stat_subs(row, f), 30, 15, 64, "10px 0 8px", 16))
        out = os.path.join(OUTDIR, slug + ".png")
        shot(page(CSS, Template(SQUARE).substitute(sq), 1080, 1080, photo), 1080, 1080, out, "sq_" + slug)
        bn = dict(f, h1=fit(name, 78, 15), cols=cols(LABELS, stat_vals(f), stat_subs(row, f), 26, 14, 62, "10px 0 8px", 14))
        shot(page(CSS, Template(BANNER).substitute(bn), 1600, 600, photo), 1600, 600,
             os.path.join(OUTDIR, slug + "-banner.png"), "bn_" + slug)
        php = os.path.join(SCRATCH, "pdf_%s.html" % slug)
        open(php, "w", encoding="utf-8").write(page(PDF_CSS, Template(PDF_BODY).substitute(f), 816, 1056, photo))
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=4000", "--print-to-pdf=" + os.path.join(PDFDIR, slug + ".pdf"),
                        "file://" + php], capture_output=True)
        if os.path.exists(out):
            ok += 1
            print("  ok", slug)
    gb = dict(f, h1=fit(name, 92, 18), cols=cols(LABELS, stat_vals(f), stat_subs(row, f), 30, 14, 56, "8px 0 6px", 15))
    gout = os.path.join(GBPDIR, slug + "-gbp.png")
    shot(page(CSS, Template(GBP).substitute(gb), 1200, 900, photo), 1200, 900, gout, "gb_" + slug)
    if os.path.exists(gout):
        gok += 1
if not GBP_ONLY:
    print("rendered %d/%d (square + banner + PDF) -> %s" % (ok, len(DATA), os.path.relpath(OUTDIR, ROOT)))
print("rendered %d/%d GBP 1200x900 -> %s" % (gok, len(DATA), os.path.relpath(GBPDIR, ROOT)))

# mirror to a stable "latest/" folder so on-site embeds never go stale month to month
LATEST = os.path.join(ROOT, "assets/img/market-reports", "latest")
if not GBP_ONLY:
    if os.path.isdir(LATEST):
        shutil.rmtree(LATEST)
    shutil.copytree(OUTDIR, LATEST, ignore=shutil.ignore_patterns("gbp-*"))
    print("mirrored -> assets/img/market-reports/latest")
