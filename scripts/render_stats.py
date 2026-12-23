#!/usr/bin/env python3
"""Fetch public GitHub contribution data and render the stats cards (dark + light, wide + narrow SVG)."""
import os, re, sys, json, datetime as dt, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glasskit import *

USER = os.environ.get("GH_USER", "Suyog0-0")
OUTDIR = os.environ.get("STATS_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "stats"))
UA = {"User-Agent": "Mozilla/5.0 (readme-stats)"}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    tok = os.environ.get("GITHUB_TOKEN")
    if tok and "api.github.com" in url: req.add_header("Authorization", "Bearer " + tok)
    with urllib.request.urlopen(req, timeout=30) as r: return r.read().decode("utf-8", "ignore")

def year_days(y):
    html_ = get("https://github.com/users/%s/contributions?from=%d-01-01&to=%d-12-31" % (USER, y, y))
    tips = {}
    for m in re.finditer(r'<tool-tip[^>]*?for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html_):
        t = m.group(2).strip(); n = re.match(r"(\d[\d,]*) contribution", t)
        tips[m.group(1)] = int(n.group(1).replace(",", "")) if n else 0
    days = {}
    for m in re.finditer(r"<td\b[^>]*>", html_):
        tag = m.group(0); d = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        if not d: continue
        i = re.search(r'\bid="([^"]+)"', tag); lvl = re.search(r'data-level="(\d)"', tag)
        cnt = tips.get(i.group(1)) if i else None
        if cnt is None: cnt = 1 if (lvl and lvl.group(1) != "0") else 0
        days[d.group(1)] = cnt
    return days

def collect():
    today = dt.date.today(); days = {}
    try:
        created = json.loads(get("https://api.github.com/users/" + USER))["created_at"][:10]
        start = int(created[:4])
    except Exception:
        created = None; start = today.year - 6
    for y in range(start, today.year + 1):
        try: days.update(year_days(y))
        except Exception as e: print("warn", y, e, file=sys.stderr)
    if created is None:
        nz = sorted(d for d, v in days.items() if v > 0)
        created = nz[0] if nz else today.isoformat()
    days = {k: v for k, v in days.items() if k <= today.isoformat()}
    return created, days, today

def compute(created, days, today):
    total = sum(days.values()); dates = sorted(days)
    longest = (0, None, None); run = 0; start = None; prev = None
    for d in dates:
        dd = dt.date.fromisoformat(d)
        if days[d] > 0:
            if prev and (dd - prev).days == 1 and run > 0: run += 1
            else: run = 1; start = dd
            if run > longest[0]: longest = (run, start, dd)
        else: run = 0
        prev = dd
    cur = (0, None, None); d = today
    if days.get(d.isoformat(), 0) == 0: d -= dt.timedelta(days=1)
    end = d; n = 0
    while days.get(d.isoformat(), 0) > 0: n += 1; d -= dt.timedelta(days=1)
    if n: cur = (n, d + dt.timedelta(days=1), end)
    year_total = sum(v for k, v in days.items() if k.startswith(str(today.year)))
    return dict(total=total, since=created, current=cur, longest=longest, year=year_total, year_label=today.year)

def fmt(d): return d.strftime("%b %-d") if d else ""
def span(t): return ("%s – %s" % (fmt(t[1]), fmt(t[2]))) if t[0] else "No active streak"

def stats_card(stats, t, cols=4):
    """Four flat tiles: icon left of the figure, hairline, label, detail. cols=2 is the phone layout."""
    P = PAL[t]; cw, h, TS = 184, 140, 44; b = ''
    cur, lon = stats['current'], stats['longest']
    since = dt.date.fromisoformat(stats['since'])
    items = [("{:,}".format(stats['total']), "", "Total contributions", "Since %s" % since.strftime("%b %Y"), 'bars'),
             ("{:,}".format(stats['year']), "", "This year", "Public, in %s" % stats['year_label'], 'calendar'),
             (str(cur[0]), "day" if cur[0] == 1 else "days", "Current streak", span(cur), 'flame'),
             (str(lon[0]), "day" if lon[0] == 1 else "days", "Longest streak", span(lon), 'trophy')]
    hues = ['blue', 'teal', 'amber', 'violet']
    for i, (num, suf, lab, sub, ic) in enumerate(items):
        size = 34 if len(num) <= 3 else 28
        g = card(0, 0, cw, h, P, 16) + tile(20, 20, TS, ic, P, hues[i])
        nx = 20 + TS + 14; base = 20 + TS / 2 + size * .36
        g += '<text x="%s" y="%s" font-size="%s" font-weight="800" letter-spacing="-1" fill="%s">%s</text>' % (nx, base, size, P['text'], num)
        if suf: g += '<text x="%s" y="%s" font-size="15" font-weight="500" fill="%s">%s</text>' % (nx + tw(num, size, True) - 1, base, P['muted'], suf)
        g += hline(20, cw - 20, 82, P)
        g += '<text x="20" y="104" font-size="14.5" font-weight="600" fill="%s">%s</text><text x="20" y="122" font-size="14" font-weight="600" fill="%s">%s</text>' % (P['text'], lab, P['muted'], sub)
        b += fade(g, 0.05 + i * 0.07, i % cols * (cw + 18), i // cols * (h + 18))
    rows = 4 // cols
    return page(cols * (cw + 18) - 18, rows * (h + 18) - 18, P, b, 1)

def main():
    created, days, today = collect(); stats = compute(created, days, today)
    os.makedirs(OUTDIR, exist_ok=True)
    for t in ("dark", "light"):
        open(os.path.join(OUTDIR, "streak-%s.svg" % t), "w", encoding="utf-8").write(stats_card(stats, t))
        open(os.path.join(OUTDIR, "streak-%s-m.svg" % t), "w", encoding="utf-8").write(stats_card(stats, t, 2))
    print(json.dumps({k: (v if not isinstance(v, tuple) else [str(x) for x in v]) for k, v in stats.items()}))

if __name__ == "__main__":
    main()
