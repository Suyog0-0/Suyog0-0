#!/usr/bin/env python3
"""Fetch public GitHub contribution data and render the stats cards (dark + light, wide + narrow SVG)."""
import os, re, sys, json, datetime as dt, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_readme import G, R, T, save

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

def meters(stats, night, cols=4):
    """Counters: one enamel plate per figure, digits on rollers. cols=2 is the phone layout."""
    face, rim, ink, soft = ('#241A12', '#5A3D29', '#F6EEDB', '#CDBFA2') if night else ('#F5E9CC', '#C9AE7C', '#23170F', '#5B4636')
    cur, lon = stats['current'], stats['longest']; days = lambda n: 'day' if n == 1 else 'days'
    items = (("{:,}".format(stats['total']), '', 'Total contributions', 'Since %s' % dt.date.fromisoformat(stats['since']).strftime('%b %Y')),
             ("{:,}".format(stats['year']), '', 'This year', 'Public, in %s' % stats['year_label']),
             (str(cur[0]), days(cur[0]), 'Current streak', span(cur)), (str(lon[0]), days(lon[0]), 'Longest streak', span(lon)))
    b = ''
    for i, (num, unit, label, detail) in enumerate(items):
        g = R(1, 1, 196, 138, face, 12, 'stroke="%s" stroke-width="2"' % rim) + ''.join('<circle cx="%s" cy="%s" r="2.5" fill="%s"/>' % (x, y, rim) for x in (11, 187) for y in (11, 129)); x = 20
        for ch in num:
            if ch == ',': g += T(x - 2, 58, 26, ',', ink, 'm'); x += 11; continue
            g += R(x, 24, 28, 42, '#120C08', 3, 'stroke="%s"' % ('#8A6A4C' if night else '#120C08')) + R(x, 24, 28, 9, '#fff', 3, 'opacity=".12"') + T(x + 14, 55, 29, ch, '#FFF6E2', 'm', 'middle') + R(x, 44.5, 28, 1, '#000', 0, 'opacity=".45"'); x += 31
        g += T(x + 5, 58, 17, unit, soft, 's') if unit else ''
        b += G(i % cols * 216, i // cols * 154, g + T(20, 95, 17, label, ink, 's') + T(20, 118, 15, detail, soft, 's'))
    return cols * 216 - 18, 4 // cols * 154 - 14, b

def main():
    created, days, today = collect(); stats = compute(created, days, today)
    os.makedirs(OUTDIR, exist_ok=True)
    for th in ('dark', 'light'):
        for sfx, cols in (('', 4), ('-m', 2)):
            w, h, b = meters(stats, th == 'dark', cols); save('streak-%s%s' % (th, sfx), w, h, b, 'GitHub contribution totals and streaks', 0, out=OUTDIR)
    print(json.dumps({k: (v if not isinstance(v, tuple) else [str(x) for x in v]) for k, v in stats.items()}))

if __name__ == "__main__":
    main()
