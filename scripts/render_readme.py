#!/usr/bin/env python3
"""Draw every README graphic in assets/readme/. Run from anywhere: python3 scripts/render_readme.py

The README is a walk above the Kathmandu valley: day in GitHub's light theme, night in its dark theme.
"-m" files are the narrow compositions for phones and tablets.
GitHub allows no responsive CSS, but an <img> with no width attribute shows at the SVG's own size and wraps like a word.
So small tiles set that size here (show=) and the README leaves width out. Standard library only."""
import base64, math, os, random
from icons_ph import PH

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets', 'readme')

def b64(*path):
    with open(os.path.join(HERE, *path), 'rb') as f: return base64.b64encode(f.read()).decode()

FONTS = {k: '@font-face{font-family:%s;font-weight:%s;src:url(data:font/woff2;base64,%s)}' % (fam, w, b64('fonts', f)) for k, fam, w, f in (
    ('r', 'D', 400, 'DMSans-400.woff2'), ('s', 'D', 600, 'DMSans-600.woff2'), ('b', 'D', 800, 'DMSans-800.woff2'), ('m', 'M', 500, 'DMMono-500.woff2'))}
CLS = {'r': '.r{font:400 1px D,system-ui,sans-serif}', 's': '.s{font:600 1px D,system-ui,sans-serif}',
       'b': '.b{font:800 1px D,system-ui,sans-serif}', 'm': '.m{font:500 1px M,ui-monospace,monospace}'}

NIGHT = dict(sky=('#0A0C16', '#1B1D33'), far='#262A45', snow='#4A5072', hill='#151A2A', hill2='#0F1420', ground='#0B110E', text='#F0E8D4', soft='#C9BDA3', accent='#F0935B',
             town=('#2B2437', '#352A3E', '#251F31', '#3D2D38'), roof='#1D1420', wall='#4A2A2A', lit='#FFC04A', dark='#171220', trim='#8C6A3A', night=True)
DAY = dict(sky=('#CFE3E8', '#F9EBD2'), far='#A9BFC9', snow='#FFFFFF', hill='#8FAE94', hill2='#6E9474', ground='#416347', text='#23170F', soft='#4E3B2D', accent='#9A3F14',
           town=('#C8714A', '#DDB07A', '#EAD6B4', '#B5623E', '#A9C0B4'), roof='#5B3328', wall='#B5623E', lit='#5B3828', dark='#5B3828', trim='#EDB63C', night=False)
FLAGS = ('#3F74B5', '#F4EFE3', '#C93A32', '#3F8F5B', '#EDB63C')

def T(x, y, size, s, fill, f='r', anchor='', extra=''):
    a = ' text-anchor="%s"' % anchor if anchor else ''
    return '<text class="%s" x="%s" y="%s" style="font-size:%spx" fill="%s"%s%s>%s</text>' % (f, x, y, size, fill, a, extra, s.replace('&', '&amp;'))

def lines(x, y, size, rows, fill, f='r', lead=1.4, anchor=''):
    return ''.join(T(x, round(y + i * size * lead, 1), size, r, fill, f, anchor) for i, r in enumerate(rows))

def R(x, y, w, h, fill, r=0, extra=''): return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" %s/>' % (x, y, w, h, r, fill, extra)
def G(x, y, body, s=1, rot=0): return '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (x, y, rot, s, body)
def icon(name, x, y, size, fill): return '<svg x="%s" y="%s" width="%s" height="%s" viewBox="0 0 256 256" fill="%s">%s</svg>' % (x, y, size, size, fill, PH[name])

def go(x, y, size, s, c):
    """A mono link label with a drawn arrow."""
    ax, k = x + (len(s) + .8) * size * .6, size * .5
    return T(x, y, size, s, c, 'm') + '<path d="M%.1f %.1f l%.1f -%.1f m-%.1f 0 h%.1f v%.1f" stroke="%s" stroke-width="%.1f" fill="none"/>' % (ax, y - 1, k, k, k * .8, k * .8, k * .8, c, size * .115)

def save(name, w, h, body, title, r=18, defs='', css='', show=0, out=OUT):
    """show: the width the image takes on the page when the README gives none."""
    show = show or w
    used = [k for k in 'rsbm' if 'class="%s"' % k in body]
    style = ''.join(FONTS[k] + CLS[k] for k in used) + css
    clip = '<clipPath id="frame"><rect width="%s" height="%s" rx="%s"/></clipPath>' % (w, h, r)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" viewBox="0 0 %s %s" role="img"><title>%s</title><style>%s</style><defs>%s%s</defs>%s</svg>'
           % (show, round(h * show / w, 2), w, h, title, style, clip, defs, '<g clip-path="url(#frame)">%s</g>' % body if r else body))
    with open(os.path.join(out, name + '.svg'), 'w', encoding='utf-8') as f: f.write(svg)

def rim(w, h): return '<rect x=".75" y=".75" width="%s" height="%s" rx="17.5" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5"/>' % (w - 1.5, h - 1.5)

# ---------------------------------------------------------------- the world

def sky(w, h, P, stars=.55):
    rnd = random.Random(7)
    d = '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % P['sky']
    d += '<radialGradient id="glow"><stop stop-color="#FFC04A" stop-opacity=".5"/><stop offset="1" stop-color="#FFC04A" stop-opacity="0"/></radialGradient>'
    b = R(0, 0, w, h, 'url(#sky)')
    if P['night']:
        for _ in range(int(w * h * stars / 2860)):
            b += '<circle cx="%d" cy="%d" r="%.1f" fill="#F0E8D4" opacity="%.2f"/>' % (rnd.randrange(w), rnd.randrange(int(h * stars)), rnd.choice((.7, .9, 1.3)), rnd.uniform(.35, .9))
    return b, d

def moon(x, y, r, P):
    """A sun by day, a crescent by night."""
    if P['night']: return '<path d="M{0} {1} A{3} {3} 0 1 0 {0} {2} A{4} {4} 0 0 1 {0} {1}Z" fill="#EADFBE"/>'.format(x + r * .3, y - r * .954, y + r * .954, r, r * 1.02)
    return '<circle cx="%s" cy="%s" r="%s" fill="#F3B65C" opacity=".2"/><circle cx="%s" cy="%s" r="%s" fill="#F3B65C"/>' % (x, y, r * 1.6, x, y, r)

def mountains(w, base, hgt, P):
    """A Himalayan skyline: jagged far ridge with snow caps, then two soft valley hills."""
    pk = ((-.02, .25), (.07, .62), (.13, .45), (.22, .95), (.30, .55), (.37, .72), (.46, .4), (.55, .78), (.63, .5), (.73, 1.0), (.82, .55), (.90, .8), (1.03, .3))
    pts = [(p * w, base - q * hgt) for p, q in pk]
    b = '<path d="M%s %s L%s L%s %sZ" fill="%s"/>' % (0, base, ' '.join('%.0f %.0f' % p for p in pts), w, base, P['far'])
    for i in (1, 3, 5, 7, 9, 11):
        (x, y), (lx, ly), (rx, ry) = pts[i], pts[i - 1], pts[i + 1]
        k = .42
        l, r = (x + (lx - x) * k, y + (ly - y) * k), (x + (rx - x) * k, y + (ry - y) * k)
        m = (l[0] + r[0]) / 2
        b += '<path d="M%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0fZ" fill="%s"/>' % (x, y, r[0], r[1], (m + r[0]) / 2, r[1] - 7, m, r[1] + 5, l[0], l[1], P['snow'])
    b += '<path d="M0 %s Q%s %s %s %s T%s %s V%s H0Z" fill="%s"/>' % (base - hgt * .22, w * .2, base - hgt * .55, w * .45, base - hgt * .18, w, base - hgt * .3, base + 40, P['hill'])
    b += '<path d="M0 %s Q%s %s %s %s T%s %s V%s H0Z" fill="%s"/>' % (base - hgt * .02, w * .3, base - hgt * .2, w * .6, base, w, base - hgt * .12, base + 40, P['hill2'])
    return b

def flags(x1, y1, x2, y2, sag, n, size=11, end=1):
    """Prayer flags on a line, always in their traditional order: blue, white, red, green, yellow."""
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2 + sag * 2
    b = '<path d="M%s %s Q%s %s %s %s" stroke="#8A7A66" stroke-width="1.2" fill="none"/>' % (x1, y1, cx, cy, x2, y2)
    for i in range(n):
        t = (i + .7) / (n + .4) * end
        x = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2; y = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2
        a = math.degrees(math.atan2(2 * (1 - t) * (cy - y1) + 2 * t * (y2 - cy), 2 * (1 - t) * (cx - x1) + 2 * t * (x2 - cx)))
        b += '<g transform="translate(%.1f %.1f) rotate(%.1f)"><path d="M%s 0H%sV%s L%s %s L%s %sZ" fill="%s"/></g>' % (
            x, y, a, -size / 2, size / 2, size * 1.25, size * .1, size * 1.08, -size / 2, size * 1.25, FLAGS[i % 5])
    return b

def town(x, end, base, P, seed, lo, hi):
    """Flat-roofed Kathmandu houses with water tanks; at night some windows are lit."""
    rnd = random.Random(seed); b = ''
    while x < end:
        w, t = rnd.randrange(32, 56), rnd.randrange(lo, hi)
        b += R(x, base - t, w, t + 30, rnd.choice(P['town'])) + R(x - 2, base - t - 4, w + 4, 5, P['roof'])
        if rnd.random() < .4: b += R(x + 7, base - t - 16, 13, 12, P['dark'], 2)
        for wy in range(base - t + 9, base - 4, 18):
            for wx in range(x + 7, x + w - 9, 14): b += R(wx, wy, 6, 9, P['lit'] if not P['night'] or rnd.random() < .42 else P['dark'], 0, '' if P['night'] else 'opacity=".55"')
        x += w + rnd.choice((0, 0, 4))
    return b

def pagoda(P):
    """A three-tiered Newar temple. Origin: centre of the lowest step. 200 wide, 246 tall."""
    b = '<circle cy="-70" r="120" fill="url(#glow)"/>' if P['night'] else ''
    b += R(-98, -14, 196, 16, P['roof']) + R(-80, -27, 160, 13, P['wall']) + R(-80, -27, 160, 3, P['trim'])
    for y, ww, wh, rw, rh in ((-27, 52, 48, 100, 42), (-111, 36, 22, 74, 36), (-164, 23, 18, 50, 46)):
        top = y - wh
        b += R(-ww, top, ww * 2, wh, P['wall'])
        n = 5 if ww > 40 else 3
        b += ''.join(R(-ww + 5 + k * (ww * 2 - 10 - 9) / (n - 1), top + 9, 9, wh - (9 if ww > 40 else 13), P['lit'] if P['night'] else P['dark'], 1) for k in range(n))
        b += ''.join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="2.5"/>' % (q * ww, top + 12, q * (rw - 14), top + 1, P['trim']) for q in (-1, 1))
        b += '<path d="M%s %s Q%s %s %s %s H%s Q%s %s %s %s L%s %s H%sZ" fill="%s"/>' % (-rw, top - 3, -rw * .6, top - 9, -ww * .5, top - rh, ww * .5, rw * .6, top - 9, rw, top - 3, rw - 7, top + 4, -rw + 7, P['roof'])
        b += '<path d="M%s %s H%s" stroke="%s" stroke-width="2.5"/>' % (-rw + 7, top + 4, rw - 7, P['trim'])
    return b + '<path d="M-7 -226 h14 l-4 -8 l-3 -16 l-3 16Z" fill="%s"/>' % P['trim']

def ground(w, y, h, P): return '<path d="M0 %s Q%s %s %s %s V%s H0Z" fill="%s"/>' % (y + 8, w * .45, y - 12, w, y + 6, h, P['ground'])
def pole(x, y, h): return R(x - 2.5, y - h, 5, h, '#7A5A3C', 2) + '<circle cx="%s" cy="%s" r="4.5" fill="#EDB63C"/>' % (x, y - h)

def kite(x, y, s=1):
    """A Dashain kite."""
    return G(x, y, '<path d="M0 34 Q-8 110 -52 184" stroke="#8A7A66" stroke-width="1.3" fill="none"/><path d="M0 -32 L28 0 L0 34 L-28 0Z" fill="#C93A32"/><path d="M0 -32 L28 0 L0 34Z" fill="#EDB63C"/><path d="M0 -32 V34 M-28 0 Q0 -16 28 0" stroke="#23170F" stroke-width="1.6" fill="none" opacity=".6"/>', s, 14)

def valley(w, h, P, sun, ridge, base, tx, tend, temple, scale, lo=34, hi=82):
    b, d = sky(w, h, P)
    b += moon(*sun, P) + mountains(w, *ridge, P) + town(tx + 14, tend, base - 14, P, 5, lo + 16, hi + 14) + G(temple, base + 8, pagoda(P), scale)
    return b + town(tx, temple - int(92 * scale), base, P, 11, lo - 8, hi - 26) + town(temple + int(96 * scale), tend, base, P, 23, lo - 8, hi - 26), d

def hero():
    for th, P in (('day', DAY), ('night', NIGHT)):
        hi = 'Kathmandu, after dark' if P['night'] else 'Kathmandu, by daylight'
        ttl = 'Suyog Sigdel, full stack developer and UI/UX designer in Kathmandu'
        ink = '#F0E8D4' if P['night'] else '#FFFFFF'
        w, h = 846, 440
        b, d = valley(w, h, P, (424, 78, 26), (330, 140), 356, 430, 850, 676, 1.12)
        b += ground(w, 356, h, P) + flags(-6, 262, 398, 268, 13, 20, 13) + pole(398, 366, 100) + kite(548, 112)
        b += T(48, 72, 17, hi, P['accent'], 'm') + T(43, 144, 80, 'Suyog', P['text'], 'b', extra=' letter-spacing="-3"') + T(43, 224, 80, 'Sigdel', P['text'], 'b', extra=' letter-spacing="-3"')
        b += T(48, 398, 23, 'Full stack developer and UI/UX designer', ink, 's') + T(48, 424, 18, 'From the Figma file to the API behind it.', ink)
        save('hero-' + th, w, h, b + (rim(w, h) if P['night'] else ''), ttl, defs=d)
        w, h = 400, 520
        b, d = valley(w, h, P, (338, 58, 22), (392, 128), 422, -6, 404, 262, .96, 30, 66)
        b += ground(w, 424, h, P) + flags(-6, 222, 112, 246, 7, 7, 13) + pole(112, 434, 188)
        b += T(28, 50, 17, hi, P['accent'], 'm') + T(25, 108, 60, 'Suyog', P['text'], 'b', extra=' letter-spacing="-2"') + T(25, 169, 60, 'Sigdel', P['text'], 'b', extra=' letter-spacing="-2"')
        b += T(28, 472, 19, 'Full stack developer, UI/UX designer', ink, 's') + T(28, 499, 17, 'From the Figma file to the API behind it.', ink)
        save('hero-%s-m' % th, w, h, b + (rim(w, h) if P['night'] else ''), ttl, defs=d)

def nav():
    """Five links, five prayer flags, in the traditional order of colours."""
    line = lambda d, c: '<path d="%s" stroke="%s" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % (d, c)
    items = (('projects', 'Projects', '#2F64A6', '#FFFFFF', lambda c: line('M42 28 h40 v30 h-40Z M54 68 h16 M42 38 h40', c)),
             ('work', 'Work', '#FBF3DF', '#2A1C12', lambda c: line('M32 68 L52 34 L63 52 L70 42 L88 68Z M52 34 V22 l12 5 l-12 5', c)),
             ('skills', 'Skills', '#B9322B', '#FFFFFF', lambda c: line('M50 30 L34 46 L50 62 M74 30 L90 46 L74 62 M66 26 L58 66', c)),
             ('education', 'Education', '#2B7146', '#FFFFFF', lambda c: line('M62 28 L30 42 L62 56 L94 42Z M42 48 V62 Q62 74 82 62 V48', c)),
             ('hello', 'Say hi', '#EDB63C', '#2A1C12', lambda c: line('M36 28 h52 v38 h-52Z M36 30 l26 20 l26 -20', c)))
    for i, (k, label, bg, ink, art) in enumerate(items):
        b = '<path d="M3 10 h118 v103 l-9.8 -5 l-9.8 5 l-9.9 -5 l-9.8 5 l-9.8 -5 l-9.9 5 l-9.8 -5 l-9.8 5 l-9.9 -5 l-9.8 5 l-9.8 -5 l-9.9 5Z" fill="%s" stroke="#23170F" stroke-opacity=".22"/>' % bg
        b += '<path d="M0 8 Q62 14 124 8" stroke="#8A7A66" stroke-width="3" fill="none"/>' + ''.join(R(x, 4, 5, 13, '#8A6A4C', 1) for x in (18, 101))
        b += art(ink) + T(62, 99, 21, label, ink, 's', 'middle')
        for sfx, show in (('', 164), ('-s', 90), ('-m', 69)): save('nav-' + k + sfx, 124, 118, b, label, 0, show=show)

# ---------------------------------------------------------------- project posters

def shot(name, x, y, w, h, r=10, rot=0, ring='#000', iw=0, dy=0):
    """A screenshot in a w x h window. iw is how wide the image is drawn, dy how much of its top is skipped."""
    i = 'c-' + name
    return '<g transform="rotate(%s %s %s)"><clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="%s"/></clipPath>' % (rot, x, y, i, x, y, w, h, r) + \
        R(x + 5, y + 9, w, h, '#000', r, 'opacity=".22"') + '<image clip-path="url(#%s)" href="data:image/jpeg;base64,%s" x="%s" y="%s" width="%s" height="2000" preserveAspectRatio="xMinYMin"/>' % (i, b64('img', name + '.jpg'), x, y - dy, iw or w) + \
        '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="none" stroke="%s" stroke-opacity=".25"/></g>' % (x, y, w, h, r, ring)

def medal(x):
    b = '<path d="M%s -4 h26 l24 96 h-26Z" fill="#B23A2E"/><path d="M%s -4 h-26 l-24 96 h26Z" fill="#D9503F"/>' % (x - 24, x + 24)
    return b + '<circle cx="%s" cy="118" r="40" fill="#B98322"/><circle cx="%s" cy="118" r="33" fill="#F1BE4B"/>' % (x, x) + T(x, 129, 30, '1st', '#3A2212', 'b', 'middle')

def posters():
    url = lambda x, y, s, c, size=17: go(x, y, size, s, c)
    # Caffeinated Chaos: coffee and cream, medal pinned over the screenshot.
    bg, ink = '#2B1D14', '#F6EEDB'
    b = R(0, 0, 846, 380, bg) + shot('caffeinated', 396, 56, 410, 284, iw=630) + medal(776)
    b += T(44, 74, 16, 'Hackathon winner, 2026', '#F1BE4B', 'm') + lines(42, 134, 50, ('Caffeinated', 'Chaos'), ink, 'b', 1.0)
    b += lines(44, 232, 19, ('A research hub for Islington', 'College. First of 38 teams, built', 'by a team I led.'), '#E2D3B8') + url(44, 342, 'Visit the site', '#F1BE4B')
    save('poster-caffeinated', 846, 380, b, 'Caffeinated Chaos')
    b = R(0, 0, 400, 500, bg) + shot('caffeinated', 28, 256, 344, 216, iw=480) + medal(330)
    b += T(28, 50, 16, 'Hackathon winner, 2026', '#F1BE4B', 'm') + lines(26, 98, 42, ('Caffeinated', 'Chaos'), ink, 'b', 1.0)
    b += lines(28, 178, 18, ('A research hub for Islington College.', 'I led the team. First of 38.'), '#E2D3B8') + url(28, 235, 'Visit the site', '#F1BE4B', 16)
    save('poster-caffeinated-m', 400, 500, b, 'Caffeinated Chaos')
    # Verity: its own yellow and teal.
    bg, ink = '#FFD54A', '#0B3338'
    b = R(0, 0, 846, 340, bg) + shot('verity', 404, 48, 402, 252, iw=560) + T(44, 66, 16, 'AI data platform', ink, 'm') + T(42, 130, 60, 'Verity', ink, 'b')
    b += lines(44, 170, 19, ('Cleans messy insurance files,', 'checks them against the originals,', 'and answers questions about them.'), ink) + url(44, 308, 'Visit the site', ink)
    save('poster-verity', 846, 340, b, 'Verity')
    b = R(0, 0, 400, 460, bg) + shot('verity', 28, 246, 344, 186, iw=420) + T(28, 48, 16, 'AI data platform', ink, 'm') + T(26, 104, 54, 'Verity', ink, 'b')
    b += lines(28, 140, 18, ('Cleans messy insurance files, checks', 'them against the originals, and', 'answers questions about them.'), ink) + url(28, 225, 'Visit the site', ink, 16)
    save('poster-verity-m', 400, 460, b, 'Verity')
    # FORELUME: Kathmandu's ridge line at night, picture first.
    P = NIGHT; ink = '#F0E8D4'
    b, d = sky(846, 340, P, .13); d = d.split('<radial')[0]; b += mountains(846, 330, 110, P) + shot('forelume', 40, 44, 390, 320, ring='#fff')
    b += T(474, 66, 16, 'Weather, checked', '#FFC98A', 'm') + T(472, 128, 54, 'FORELUME', ink, 'b', extra=' letter-spacing="-1"')
    b += lines(474, 168, 19, ('Three forecast models, scored against', 'what Kathmandu’s airport actually', 'recorded.'), '#D9CFB8') + url(474, 308, 'Visit the site', '#FFC98A')
    b += rim(846, 340)
    save('poster-forelume', 846, 340, b, 'FORELUME', defs=d)
    b, d = sky(400, 460, P, .07); b += mountains(400, 450, 90, P) + shot('forelume', 28, 246, 344, 236, ring='#fff')
    b += T(28, 48, 16, 'Weather, checked', '#FFC98A', 'm') + T(26, 102, 50, 'FORELUME', ink, 'b', extra=' letter-spacing="-1"') + lines(28, 140, 18, ('Three forecast models, scored against', 'what Kathmandu’s airport actually', 'recorded.'), '#D9CFB8') + url(28, 225, 'Visit the site', '#FFC98A', 16)
    b += rim(400, 460)
    save('poster-forelume-m', 400, 460, b, 'FORELUME', defs=d)
    # FinLaya and DajuVai sit as a pair, so one tall composition serves every width. FinLaya: its ember orange.
    bg, ink = '#F0803C', '#211006'
    b = R(0, 0, 400, 460, bg) + shot('finlaya', 28, 246, 344, 194, ring='#fff') + T(28, 48, 16, 'Final year project', ink, 'm') + T(26, 104, 54, 'FinLaya', ink, 'b')
    b += lines(28, 140, 18, ('Splits a salary across budgets,', 'tracks loans and savings goals, and', 'sends budget alerts.'), ink) + url(28, 225, 'Visit the site', ink, 16)
    save('poster-finlaya', 400, 460, b, 'FinLaya')
    # DajuVai: two phone screens on a green table, tilted like prints.
    bg, ink = '#1F4D3D', '#F6EEDB'
    b = R(0, 0, 400, 460, bg) + shot('dajuvai-2', 216, 252, 190, 226, 14, 6) + shot('dajuvai-1', 32, 270, 190, 226, 14, -6)
    b += T(28, 48, 16, 'Interface design', '#F1BE4B', 'm') + T(26, 104, 54, 'DajuVai', ink, 'b') + lines(28, 140, 18, ('A full e-commerce design in Figma,', 'from the first screen to a clickable', 'prototype.'), '#DCE5D6') + url(28, 225, 'Open the prototype', '#F1BE4B', 16)
    save('poster-dajuvai', 400, 460, b, 'DajuVai')

def covers():
    """Three pinned prints and a text-only card for the portfolio. Upright in a row on desktop, picture beside text on phones."""
    ink = '#2A1C12'
    aw = ''.join('<path d="M%s 26 h24 v42 a12 12 0 0 1 -24 0Z" fill="%s"/>' % (36 + i * 24, ('#F6EEDB', '#D9503F')[i % 2]) for i in range(6))
    shop = R(0, 0, 216, 152, '#2F5D50') + R(42, 58, 132, 70, '#1C3B32') + R(52, 76, 40, 52, '#D8B98A', 1) + R(55, 79, 34, 49, '#F1BE4B', 1) + R(60, 84, 24, 20, '#A9CDD6', 1) + '<circle cx="84" cy="112" r="2" fill="#3A2212"/>' + \
        R(102, 78, 64, 38, '#D8B98A', 1) + R(105, 81, 58, 32, '#A9CDD6') + R(110, 98, 12, 15, '#B4552D', 1) + R(125, 92, 10, 21, '#F6EEDB', 1) + '<path d="M141 96 l5 -6 l3 3 l3 -3 l5 6 l-3 3 v14 h-10 v-14Z" fill="#8E2F2A"/>' + R(36, 20, 144, 8, '#1C3B32') + aw + R(0, 128, 216, 24, '#C9AE7C') + R(0, 128, 216, 3, '#8A7A66')
    # Chess: a knight picked up, with its legal squares marked.
    sq = ''.join(R(x * 36, y * 36, 36, 36, ('#D8B98A', '#8A5A3A')[(x + y) % 2]) for x in range(6) for y in range(5))
    pawn = lambda x, y, c: G(x * 36 + 18, y * 36 + 31, '<path d="M-11 0 h22 v-4 h-3 q-3 -7 -3.5 -14 h2.5 v-3 h-14 v3 h2.5 q-.5 7 -3.5 14 h-3Z" fill="%s"/><circle cy="-23" r="6" fill="%s"/>' % (c, c))
    rook = lambda x, y, c: G(x * 36 + 18, y * 36 + 31, '<path d="M-12 0 h24 v-5 h-3 l-2 -14 h4 v-10 h-5 v4 h-3.5 v-4 h-5 v4 h-3.5 v-4 h-5 v10 h4 l-2 14 h-3Z" fill="%s"/>' % c)
    knight = lambda x, y, c: G(x * 36 + 18, y * 36 + 31, '<path d="M-12 0 h25 v-5 q0 -20 -13 -25 l-2 -4 l-4 5 q-7 4 -9 14 l-2 4 l4 4 l5 -4 q4 0 6 -2 q0 6 -8 9Z" fill="%s"/>' % c)
    dots = ''.join('<circle cx="%s" cy="%s" r="6" fill="#23170F" opacity=".45"/>' % (x * 36 + 18, y * 36 + 18) for x, y in ((1, 0), (3, 0), (0, 1), (0, 3), (4, 3), (1, 4), (3, 4)))
    board = sq + R(72, 72, 36, 36, '#EDB63C', 0, 'opacity=".75"') + R(144, 36, 36, 36, '#C93A32', 0, 'opacity=".55"') + dots + knight(2, 2, '#FFF8E8') + pawn(3, 3, '#FFF8E8') + pawn(5, 3, '#FFF8E8') + pawn(4, 1, '#1B110A') + rook(5, 0, '#1B110A') + pawn(2, 0, '#1B110A')
    items = (('aastha', 'De Aastha Store', 'Next.js, offline', ('A mobile-first', 'department store site,', 'from Figma to Next.js.'), 'See my portfolio', '#EDB63C', shop),
             ('renu', 'Renu Dahal site', 'Next.js, offline', ('A bilingual political', 'site with a dashboard', 'for its content.'), 'See my portfolio', '#3F74B5', shot('renu', 0, 0, 216, 152, 0)),
             ('chess', 'Chess in Flutter', 'Flutter, ongoing', ('Tap to move, with legal', 'move checks. Play an', 'engine or a friend.'), 'See the code', '#3F8F5B', board))
    def words(x, y, t, med, rows, cta): return T(x, y, 22, t, ink, 'b') + T(x, y + 23, 15, med, '#6B4A32', 'm') + lines(x, y + 49, 16, rows, ink, 'r', 1.32) + go(x, y + 116, 15, cta, '#8E3517')
    pin = lambda x, c: '<circle cx="%s" cy="15" r="10" fill="#000" opacity=".2"/><circle cx="%s" cy="11" r="9" fill="%s"/><circle cx="%s" cy="8" r="2.6" fill="#fff" opacity=".7"/>' % (x + 2, x, c, x - 3)
    clip = '<clipPath id="art"><rect width="216" height="152"/></clipPath>'
    for i, (k, t, med, rows, cta, c, art) in enumerate(items):
        art = '<g clip-path="url(#art)">%s</g><rect width="216" height="152" fill="none" stroke="#000" stroke-opacity=".25"/>' % art
        paper = lambda w, h: R(2, 5, w, h, '#000', 5, 'opacity=".2"') + R(0, 0, w, h, '#F5E9CC', 5)
        g = paper(264, 348) + G(12, 12, art, 1.111) + words(16, 212, t, med, rows, cta)
        save('card-' + k, 282, 374, G(4 + i * 5, 14, g, 1, (-.5, .4, -.4)[i]) + G(8, 4, pin(128 + i * 5, c)), t, 0, defs=clip)
        g = paper(394, 164) + G(12, 24, art, .74) + words(188, 33, t, med, rows, cta)
        save('card-%s-m' % k, 400, 184, G(2, 12, g) + G(0, 4, pin(93, c)), t, 0, defs=clip, show=424)
    # The portfolio is shown by its address alone, so this card does not depend on how the site looks.
    ribbon = lambda w: ''.join(R(i * w / 5, 0, w / 5 + 1, 10, c) for i, c in enumerate(FLAGS))
    bg, cream, soft = '#1C3550', '#FBF3DF', '#C9D6E2'
    b = R(0, 0, 846, 236, bg) + ribbon(846) + T(44, 58, 16, 'My portfolio', '#F1BE4B', 'm') + T(40, 130, 74, 'suyogsigdel.com.np', cream, 'b', extra=' letter-spacing="-2.5"')
    save('card-portfolio', 846, 236, b + T(44, 172, 19, 'My projects, skills and background in more depth, plus my résumé.', soft) + go(44, 208, 17, 'Visit my portfolio', '#F1BE4B'), 'My portfolio')
    b = R(0, 0, 400, 300, bg) + ribbon(400) + T(28, 54, 16, 'My portfolio', '#F1BE4B', 'm') + lines(25, 116, 58, ('suyogsigdel', '.com.np'), cream, 'b', .98)
    save('card-portfolio-m', 400, 300, b + lines(28, 212, 18, ('My projects, skills and background', 'in more depth, plus my résumé.'), soft) + go(28, 272, 16, 'Visit my portfolio', '#F1BE4B'), 'My portfolio')

# ---------------------------------------------------------------- work, skills, badges

def route():
    """The timeline as a climb. Each stop has a flag; the summit is still ahead."""
    stops = (('2021–23', '10+2 Science', 'Pathshala Nepal', 'Foundation', '#3F74B5'), ('2023–26', 'BSc Computing', 'First Class,', 'Islington College', '#FBF3DF'),
             ('2025', 'Internship', 'Full stack, at', 'Leaflet Digital', '#C93A32'), ('2026', 'Hackathon', 'First of 38 teams', 'at Islington', '#3F8F5B'), ('Next', 'Still open', '', '', '#EDB63C'))
    def stop(x, y, c, last=False, left=False):
        flag = '<path d="M2 -46 h32 l-8 9 l8 9 h-32Z" fill="%s" stroke="#23170F" stroke-opacity=".35"/>' % c
        return G(x, y, R(-2, -48, 4, 50, '#F0E8D4' if last else '#7A5A3C', 1) + ('<g transform="scale(-1 1)">%s</g>' % flag if left else flag) + '<circle r="8" fill="#23170F"/><circle r="5" fill="%s"/>' % c)
    for th, P, panel, ink, soft, year in (('day', DAY, '#F7EEDA', '#23170F', '#4E3B2D', '#23170F'), ('night', NIGHT, '#141A26', '#F6EEDB', '#CBD3DC', '#F1BE4B')):
        w, h = 846, 390; b, d = sky(w, h, P)
        xs = [92 + i * 166 for i in range(5)]; ys = (222, 206, 178, 146, 104)
        near, snow = ('#2F5D50', '#FFFFFF') if th == 'day' else ('#1E3A35', '#7D86AD')
        b += mountains(w, 258, 112, P)
        b += '<path d="M0 238 L92 222 L170 226 L258 206 L340 204 L424 178 L500 172 L590 146 L670 128 L756 104 L800 138 L846 158 V280 H0Z" fill="%s"/>' % near
        b += '<path d="M756 104 L712 117 L730 124 L746 118 L762 130 L776 120Z" fill="%s"/>' % snow
        b += '<path d="M0 246 Q46 226 92 222 C150 238 200 218 258 206 S360 206 424 178 S530 170 590 146 S700 128 756 104" fill="none" stroke="#F1BE4B" stroke-width="3.5" stroke-dasharray="2 9" stroke-linecap="round"/>'
        b += R(0, 270, w, 120, panel)
        for (yr, t, l1, l2, c), x, y in zip(stops, xs, ys):
            b += stop(x, y, c, yr == 'Next') + T(x, y - 60, 24, yr, year, 'm', 'middle') + T(x, 305, 20, t, ink, 's', 'middle') + lines(x, 331, 17, (l1, l2), soft, 'r', 1.35, 'middle')
        save('route-' + th, w, h, b + (rim(w, h) if P['night'] else ''), 'Timeline as a climbing route', defs=d)
        # Phones read the same climb as a trail map, top to bottom.
        wall, rings = ('#E3E6CF', '#5E7F62') if th == 'day' else ('#17212B', '#7FA08A')
        b = R(0, 0, 400, 640, wall) + '<g fill="none" stroke="%s" stroke-opacity=".28" stroke-width="1.5">' % rings
        for cx, cy, n in ((372, 86, 7), (20, 330, 6), (384, 560, 8)): b += ''.join('<path d="M%s %s q%s -%s %s -%s t%s %s t-%s %s t-%s -%sZ"/>' % (cx - k * 26, cy, k * 8, k * 24, k * 28, k * 20, k * 26, k * 22, k * 24, k * 22, k * 30, k * 24) for k in range(1, n))
        yy = [92 + i * 125 for i in range(5)]
        b += '</g><path d="M60 -10 Q40 40 60 92 ' + ' '.join('C%s %s %s %s 60 %s' % ((104, 16)[i % 2], y + 40, (104, 16)[i % 2], y + 85, y + 125) for i, y in enumerate(yy[:-1])) + '" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>' % ('#9A3F14' if th == 'day' else '#F1BE4B')
        for i, ((yr, t, l1, l2, c), y) in enumerate(zip(stops, yy)):
            b += stop(60, y, c, left=i % 2 == 1) + T(120, y - 28, 18, yr, '#8A3812' if th == 'day' else year, 'm') + T(120, y, 24, t, ink, 's') + T(120, y + 26, 17, (l1 + ' ' + l2).strip(), soft)
        save('route-%s-m' % th, 400, 640, b + (rim(400, 640) if P['night'] else ''), 'Timeline as a trail map')

def skills():
    """A chest of drawers, one per area, with walking gear on top."""
    D = {'Languages': ('#2F6B7A', 'TypeScript, JavaScript,', 'Python, Java, Dart'), 'Frontend': ('#A9552A', 'React, Next.js,', 'Tailwind CSS, shadcn/ui'), 'Backend': ('#3F6B4C', 'Node.js, Express.js,', 'JWT authentication'),
         'Data': ('#8E2F2A', 'PostgreSQL, MongoDB,', 'Supabase'), 'Mobile': ('#4A4E7A', 'Flutter'), 'Design': ('#5B3A54', 'Figma'), 'Cloud and DevOps': ('#7A4E30', 'Docker, GitHub Actions,', 'AWS, Vercel, Render')}
    def drawer(k, x, y, w, h):
        c, *rows = D[k]; pw = len(k) * 10.4 + 24
        g = R(x, y + 3, w, h, '#120B07', 5) + R(x, y, w, h, c, 5) + '<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5"/>' % (x + 6, y + 6, w - 12, h - 12)
        g += R(x + 18, y + 16, pw, 26, '#F5E9CC', 2) + T(x + 18 + pw / 2, y + 34.5, 17, k, '#2A1C12', 'm', 'middle') + lines(x + 19, y + 67, 20, rows, '#FFF6E2', 's', 1.3)
        return g + '<circle cx="%s" cy="%s" r="10" fill="#120B07" opacity=".35"/><circle cx="%s" cy="%s" r="9" fill="#EDB63C"/><circle cx="%s" cy="%s" r="3" fill="#FFF1C4"/>' % (x + w - 30, y + h / 2 + 3, x + w - 30, y + h / 2, x + w - 33, y + h / 2 - 3)
    def gear(w, y, night):
        """Rolled mat, enamel mug, rope and a lantern. The lantern is lit at night."""
        b = R(0, 0, w, y, '#243B33' if night else '#C5D6C4') + ''.join(R(x, 0, 1, y, '#fff' if night else '#2F5D50', 0, 'opacity=".08"') for x in range(20, w, 28))
        b += R(38, y - 44, 118, 44, '#C93A32', 20) + R(66, y - 44, 9, 44, '#23170F') + R(116, y - 44, 9, 44, '#23170F') + '<circle cx="142" cy="%s" r="20" fill="#8E2F2A"/><circle cx="142" cy="%s" r="12" fill="none" stroke="#E8A79B" stroke-width="3"/><circle cx="142" cy="%s" r="4" fill="#E8A79B"/>' % (y - 22, y - 22, y - 22)
        b += R(190, y - 34, 34, 34, '#FBF3DF', 4) + R(188, y - 36, 38, 6, '#2F64A6', 3) + '<path d="M224 %s h7 a8 8 0 0 1 0 17 h-7" stroke="#FBF3DF" stroke-width="5" fill="none"/>' % (y - 27)
        if w > 500: b += ''.join('<ellipse cx="%s" cy="%s" rx="38" ry="9" fill="none" stroke="%s" stroke-width="7"/>' % (430 + (k % 2) * 3, y - 11 - k * 9, ('#EDB63C', '#D99A2B')[k % 2]) for k in range(4)) + '<path d="M466 %s q22 8 40 6" stroke="#EDB63C" stroke-width="7" fill="none" stroke-linecap="round"/>' % (y - 12)
        x = w - 74
        if night: b += '<radialGradient id="lit"><stop stop-color="#FFC04A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC04A" stop-opacity="0"/></radialGradient><circle cx="%s" cy="%s" r="78" fill="url(#lit)"/>' % (x, y - 32)
        b += '<path d="M%s %s a17 17 0 0 1 34 0" stroke="#3A2A20" stroke-width="4" fill="none"/>' % (x - 17, y - 58) + R(x - 20, y - 60, 40, 8, '#2F5D50', 3) + R(x - 15, y - 52, 30, 42, '#FFE7AE' if night else '#F6EEDB', 2) + R(x - 22, y - 11, 44, 11, '#2F5D50', 3)
        return b + '<path d="M%s %s q-9 -12 0 -24 q9 12 0 24Z" fill="%s"/>' % (x, y - 16, '#F08A2C' if night else '#C9B48C') + R(x - 16, y - 52, 3, 42, '#2F5D50') + R(x + 13, y - 52, 3, 42, '#2F5D50')
    for th, night, wood, top in (('day', False, '#8A5A3A', '#B07A4C'), ('night', True, '#3A2417', '#6B452C')):
        w, y = 846, 92
        b = gear(w, y, night) + R(0, y, w, 400, wood) + R(0, y, w, 10, top)
        for k, x, r, dw in (('Languages', 18, 0, 398), ('Frontend', 430, 0, 398), ('Backend', 18, 1, 398), ('Data', 430, 1, 398), ('Mobile', 18, 2, 192), ('Design', 224, 2, 192), ('Cloud and DevOps', 430, 2, 398)): b += drawer(k, x, y + 26 + r * 122, dw, 108)
        save('skills-' + th, w, 494, b, 'Skills')
        w = 400; b = gear(w, y, night) + R(0, y, w, 800, wood) + R(0, y, w, 10, top)
        for k, x, r, dw in (('Languages', 16, 0, 368), ('Frontend', 16, 1, 368), ('Backend', 16, 2, 368), ('Data', 16, 3, 368), ('Cloud and DevOps', 16, 4, 368), ('Mobile', 16, 5, 178), ('Design', 206, 5, 178)): b += drawer(k, x, y + 26 + r * 122, dw, 108)
        save('skills-%s-m' % th, w, 860, b, 'Skills')

def badges():
    """Certificates and training badges as patches sewn on a canvas pack."""
    items = (('AWS', 'Cloud', 'Foundations', '#A9552A'), ('AWS', 'Data', 'Engineering', '#2F6B7A'), ('AWS', 'Machine', 'Learning', '#8E2F2A'), ('AWS', 'ML for', 'NLP', '#D9A53A'),
             ('AWS', 'Cloud', 'Quest', '#2F64A6'), ('Leapfrog', 'Fullstack', 'Training', '#4A4E7A'), ('Islington', 'Flutter', 'and Dart', '#B4552D'), ('Islington', 'Data', 'Structures', '#5B3A54'))
    shapes = ('M14 0 H162 L176 14 V108 L162 122 H14 L0 108 V14Z', 'M61 0 H115 A61 61 0 0 1 115 122 H61 A61 61 0 0 1 61 0Z', 'M0 0 H176 V84 Q176 100 160 105 L88 124 L16 105 Q0 100 0 84Z', 'M26 0 H150 L176 61 L150 122 H26 L0 61Z')
    def patch(i, x, y, rot):
        by, a, c, col = items[i]; ink = '#23170F' if col == '#D9A53A' else '#FFF6E2'; d = shapes[(i + i // 4) % 4]
        g = G(3, 6, '<path d="%s" fill="#000" opacity=".28"/>' % d) + '<path d="%s" fill="%s" stroke="#F5E9CC" stroke-width="5" stroke-linejoin="round"/>' % (d, col)
        g += G(7.5, 5.3, '<path d="%s" fill="none" stroke="%s" stroke-opacity=".6" stroke-width="1.8" stroke-dasharray="6 5"/>' % (d, ink), .913)
        return '<g transform="translate(%s %s) rotate(%s 88 61)">%s</g>' % (x, y, rot, g + T(88, 34, 16, by, ink, 'm', 'middle') + lines(88, 62, 24, (a, c), ink, 'b', 1.04, 'middle'))
    weave = '<pattern id="weave" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 1 H6 M0 4 H6" stroke="#000" stroke-opacity=".10"/><path d="M1 0 V6 M4 0 V6" stroke="#fff" stroke-opacity=".05"/></pattern>'
    def canvas(w, h): return R(0, 0, w, h, '#4C5A3C') + R(0, 0, w, h, 'url(#weave)') + '<rect x="9" y="9" width="%s" height="%s" rx="12" fill="none" stroke="#D8C08A" stroke-opacity=".7" stroke-width="2" stroke-dasharray="9 6"/>' % (w - 18, h - 18)
    rots = (-2, 1.5, -1, 2, 1.5, -1.5, 2, -1.5)
    save('badges', 846, 326, canvas(846, 326) + ''.join(patch(i, 26 + i % 4 * 206, 28 + i // 4 * 144, rots[i]) for i in range(8)), 'Badge patches', defs=weave)
    save('badges-m', 400, 604, canvas(400, 604) + ''.join(patch(i, 16 + i % 2 * 192, 24 + i // 2 * 144, rots[i]) for i in range(8)), 'Badge patches', defs=weave)

# ---------------------------------------------------------------- stay curious

def post():
    """One scene: an airmail envelope covered in stamps, with two postcards sliding out from under it."""
    P = lambda d, fill='none', st='', sw=2: '<path d="%s" fill="%s"%s stroke-linecap="round" stroke-linejoin="round"/>' % (d, fill, ' stroke="%s" stroke-width="%s"' % (st, sw) if st else '')
    C = lambda x, y, r, fill: '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, fill)
    # Each scene fills a 102 x 102 picture.
    items = (
        ('Travel', '#235C6B', R(0, 0, 102, 102, '#BFE0E6') + C(80, 24, 11, '#F3B65C') + P('M-4 102 L30 44 L50 74 L70 52 L108 102Z', '#6F93A3') + P('M30 44 L41 60 L33 57 L27 63 L20 61Z M70 52 L80 65 L71 62 L62 66Z', '#fff')
         + P('M0 92 Q40 74 102 88 V102 H0Z', '#4E7A56') + '<path d="M4 40 Q22 34 36 24" stroke="#fff" stroke-width="2" stroke-dasharray="4 4" fill="none"/>' + G(46, 19, P('M0 -14 q3 2 3 9 l13 8 v4 l-13 -4 v7 l4 3 v3 l-7 -2 l-7 2 v-3 l4 -3 v-7 l-13 4 v-4 l13 -8 q0 -7 3 -9Z', '#8E2F2A'), .95, 55)),
        ('Fitness', '#A34A25', R(0, 0, 102, 102, '#F6D7A0') + C(51, 46, 30, '#EFA36B') + R(0, 80, 102, 22, '#7A3B22') + R(6, 52, 90, 5, '#3A2A20', 2)
         + ''.join(R(x, 54.5 - h / 2, w, h, c, 2) for x, w, h, c in ((12, 9, 51, '#23170F'), (22, 7, 38, '#8E2F2A'), (81, 9, 51, '#23170F'), (73, 7, 38, '#8E2F2A')))),
        ('Arts', '#8E2F2A', R(0, 0, 102, 102, '#F6CFC0') + P('M51 10 L22 98 M51 10 L80 98 M51 60 V96', st='#6B452C', sw=5) + R(20, 20, 62, 50, '#FFF8E8', 1) + R(25, 25, 52, 40, '#CFE3E8') + C(63, 36, 6, '#E8834A')
         + P('M25 65 V54 L40 38 L54 56 L62 48 L77 60 V65Z', '#2F5D50') + R(16, 69, 70, 5, '#6B452C', 1) + C(14, 92, 5, '#EDB63C') + C(90, 90, 6, '#3F74B5')),
        ('Swimming', '#1F5F8B', R(0, 0, 102, 102, '#62B5CB') + ''.join('<path d="M0 %s H102" stroke="#fff" stroke-width="5"/><path d="M0 %s H102" stroke="#C93A32" stroke-width="5" stroke-dasharray="9 9"/>' % (y, y) for y in (20, 82))
         + P('M6 44 q5 -5 10 0 M4 58 q5 -5 10 0 M80 34 q5 -5 10 0 M78 70 q5 -5 10 0', st='#D8F0F4', sw=2.5) + P('M24 51 H54', st='#B5744A', sw=13) + R(24, 44.5, 13, 13, '#23170F', 4) + P('M52 47 Q66 28 84 40', st='#B5744A', sw=7) + P('M48 56 L34 70', st='#B5744A', sw=7) + C(67, 51, 10, '#B5744A') + P('M57 50 a10 10 0 0 1 20 0Z', '#C93A32')),
        ('Photography', '#4A4E7A', R(0, 0, 102, 102, '#DCDDF0') + P('M51 60 L26 104 M51 60 L76 104 M51 60 V104', st='#5B3828', sw=5) + R(36, 18, 30, 14, '#23170F', 3) + R(14, 27, 74, 46, '#33304A', 6) + R(14, 38, 74, 5, '#E8834A')
         + C(51, 50, 20, '#F6EEDB') + C(51, 50, 16, '#23170F') + C(51, 50, 11, '#3C8294') + P('M43 55 L49 46 L53 52 L56 49 L60 55Z', '#CFE3E8') + C(79, 33, 2.5, '#C93A32')),
        ('Table tennis', '#3F6B4C', R(0, 0, 102, 102, '#D6E6CC') + P('M22 48 H80 L98 88 H4Z', '#2F6B7A', '#fff', 2.5) + P('M51 48 V88', st='#fff', sw=2) + P('M22 84 V102 M80 84 V102', st='#3A2A20', sw=4) + R(9, 54, 84, 13, '#F6EEDB', 0, 'opacity=".75"') + R(9, 52, 84, 3, '#fff')
         + '<g transform="rotate(38 76 34)">' + R(72, 42, 8, 22, '#B98322', 2) + '<ellipse cx="76" cy="30" rx="15" ry="17" fill="#C93A32"/></g>' + C(38, 26, 5, '#E8834A')))
    def stamp(i, rot):
        label, dark, scene = items[i]; w, h, n, m = 124, 156, 8, 10
        holes = ''.join('<circle cx="%.1f" cy="%s" r="4.6"/>' % ((k + .5) * w / n, y) for k in range(n) for y in (0, h)) + ''.join('<circle cx="%s" cy="%.1f" r="4.6"/>' % (x, (k + .5) * h / m) for k in range(m) for x in (0, w))
        g = '<mask id="p%d"><rect width="%d" height="%d" fill="#fff"/><g fill="#000">%s</g></mask><g mask="url(#p%d)">' % (i, w, h, holes, i) + R(0, 0, w, h, '#FFFDF6')
        g += '<clipPath id="s%d"><rect width="102" height="102"/></clipPath><g transform="translate(11 11)" clip-path="url(#s%d)">%s</g>' % (i, i, scene) + R(11, 113, 102, 32, dark)
        g += '</g>'
        g = R(3, 5, w - 2, h - 2, '#000', 3, 'opacity=".16"') + g
        return '<g transform="rotate(%s 62 78)">%s</g>' % (rot, g + T(62, 134.5, 17 if len(label) < 11 else 15.5, label, '#FFFFFF', 's', 'middle'))
    rots = (-2.5, 1.5, -1, 2.5, -1.5, 2)
    paper, ink = '#F5E9CC', '#2A1C12'
    def card(pid, bg, scene, title, rows):
        g = R(4, 8, 404, 256, '#000', 6, 'opacity=".22"') + R(0, 0, 404, 256, paper, 6) + '<clipPath id="%s"><rect x="14" y="14" width="376" height="136"/></clipPath><g clip-path="url(#%s)">%s</g>' % (pid, pid, R(14, 14, 376, 136, bg) + scene)
        return g + T(18, 184, 25, title, ink, 'b') + lines(18, 210, 18.5, rows, ink, 'r', 1.25)
    hills = '<circle cx="316" cy="56" r="22" fill="#E8834A"/><path d="M14 112 L84 56 L132 98 L196 42 L268 106 L330 74 L390 110 V150 H14Z" fill="#8FAE94"/><path d="M14 126 Q120 94 220 122 T390 114 V150 H14Z" fill="#4E7A56"/>'
    hills += R(150, 92, 104, 42, '#F6EEDB') + '<path d="M142 94 L202 68 L262 94Z" fill="#B4552D"/>' + R(194, 110, 16, 24, '#2F6B7A') + ''.join(R(x, 104, 16, 14, '#2F6B7A') for x in (162, 226)) + flags(8, 34, 142, 93, 6, 8, 9)
    globe = '<circle cx="202" cy="160" r="110" fill="#3C8294"/>' + ''.join('<ellipse cx="202" cy="160" rx="%s" ry="110" fill="none" stroke="#8FC0C9" stroke-width="1.5"/>' % x for x in (32, 72, 110))
    globe += ''.join('<path d="M%.0f %s Q202 %s %.0f %s" fill="none" stroke="#8FC0C9" stroke-width="1.5"/>' % (202 - q, y, y - 14, 202 + q, y) for y in (90, 124) for q in (math.sqrt(110 ** 2 - (160 - y) ** 2),))
    for i, x in enumerate((30, 82, 134, 240, 292, 344)): globe += R(x - 1.5, 84, 3, 70, '#F6EEDB') + '<path d="M%s 86 h30 l-7 9 l7 9 h-30Z" fill="%s"/>' % (x + 1, FLAGS[i % 5])
    dhading = card('pic1', '#F6D7A0', hills, 'Dhading, 2021', ('Outreach volunteer, Pathshala', 'Nepal Foundation'))
    mun = card('pic2', '#2F6B7A', globe, 'Model United Nations, 2022', ('Organising committee,', 'Pathshala MUN'))
    def envelope(w, h):
        """Airmail: striped edge, flap crease, cream paper."""
        n = int((w + h) / 34) + 2
        stripes = ''.join('<path d="M%s 0 h17 l-%s %s h-17Z" fill="%s"/>' % (k * 34, h, h, ('#C93A32', '#3F74B5')[k % 2]) for k in range(n))
        return R(5, 10, w, h, '#000', 8, 'opacity=".22"') + '<clipPath id="env"><rect width="%s" height="%s" rx="8"/></clipPath><g clip-path="url(#env)">' % (w, h) + R(0, 0, w, h, paper) + stripes + R(12, 12, w - 24, h - 24, paper, 3) + '</g>'
    def mark(x, y, s=1):
        """Postmark: rings, place name and cancelling waves."""
        g = '<g fill="none" stroke="#2A1C12" stroke-width="2.2"><circle r="46"/><circle r="36" stroke-width="1.4"/>' + ''.join('<path d="M50 %s q14 -9 28 0 t28 0 t28 0"/>' % d for d in (-22, -7, 8, 23)) + '</g>'
        return '<g transform="translate(%s %s) rotate(-9) scale(%s)" opacity=".62">%s</g>' % (x, y, s, g + T(0, 5, 11.5, 'Kathmandu', '#2A1C12', 'm', 'middle'))
    def table(w, h): return R(0, 0, w, h, wood) + ''.join(R(0, y, w, 2, '#000', 0, 'opacity=".13"') for y in range(74, h, 74)) + ''.join(R(x % w, y, 2, 74, '#000', 0, 'opacity=".13"') for y, x in zip(range(2, h, 74), range(210, 9999, 397)))
    def address(x, y, z): return T(x, y, z * .36, 'To anyone', '#6B4A32', 'm') + lines(x - 2, y + z * 1.05, z, ('still', 'curious'), ink, 'b', .95)
    for th, wood in (('day', '#A94F2B'), ('night', '#57271A')):
        lamp = lambda x, y, q: '<radialGradient id="lamp"><stop stop-color="#FFB45C" stop-opacity=".5"/><stop offset="1" stop-color="#FFB45C" stop-opacity="0"/></radialGradient><circle cx="%s" cy="%s" r="%s" fill="url(#lamp)"/>' % (x, y, q) if th == 'night' else ''
        # Postcards first: the envelope lies on top of them.
        b = table(846, 600) + lamp(300, 250, 460) + G(36, 338, dhading, .93, -3) + G(436, 326, mun, .93, 2.5)
        b += G(26, 34, envelope(792, 318) + address(48, 74, 66) + mark(262, 90, .8) + ''.join(G(398 + k % 3 * 122, 24 + k // 3 * 140, stamp(k, rots[k]), .85) for k in range(6)), 1, -1)
        save('post-' + th, 846, 600, b, 'Post on a table')
        b = table(400, 984) + lamp(200, 330, 360) + G(24, 724, mun, .9, 2) + G(16, 508, dhading, .9, -2.5)
        b += G(15, 22, envelope(370, 516) + address(34, 58, 54) + mark(250, 78, .76) + ''.join(G(24 + k % 3 * 111, 190 + k // 3 * 150, stamp(k, rots[k]), .84) for k in range(6)), 1, -1)
        save('post-%s-m' % th, 400, 984, b, 'Post on a table')

def closing():
    def plane(x, y, s): return G(x, y, '<path d="M60 -34 L-50 -6 L-16 6Z" fill="#FFFFFF"/><path d="M60 -34 L-16 6 L-14 32Z" fill="#B9AE98"/><path d="M60 -34 L-6 12 L26 26Z" fill="#F1E6CC"/>', s)
    trail = lambda d, P: '<path d="%s" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="3 10" stroke-linecap="round"/>' % (d, P['accent'])
    for th, P in (('day', DAY), ('night', NIGHT)):
        ink = '#F0E8D4' if P['night'] else '#FFFFFF'; dot = '<tspan fill="%s">.</tspan>' % P['accent']
        w, h = 846, 420
        b, d = valley(w, h, P, (628, 58, 22), (300, 130), 326, 520, 850, 716, .62, 24, 58)
        b += ground(w, 326, h, P) + trail('M330 336 C420 300 470 210 540 224 S560 300 510 280 S560 190 694 152', P) + plane(752, 118, 1.15)
        b += T(44, 136, 92, 'Write to me' + dot, P['text'], 'b', extra=' letter-spacing="-2.5"')
        b += T(48, 372, 22, 'Send me an email ↗', ink, 's') + T(48, 399, 16, 'Designed and built by Suyog Sigdel, Kathmandu', ink)
        save('closing-' + th, w, h, b + (rim(w, h) if P['night'] else ''), 'Write to me', defs=d)
        w, h = 400, 520
        b, d = valley(w, h, P, (338, 62, 22), (392, 120), 424, -6, 404, 276, .62, 26, 58)
        b += ground(w, 426, h, P) + trail('M44 330 C66 268 118 236 158 254 S160 314 126 298 S186 262 258 250', P) + plane(312, 226, .950)
        b += T(25, 112, 76, 'Write', P['text'], 'b', extra=' letter-spacing="-2"') + T(25, 188, 76, 'to me' + dot, P['text'], 'b', extra=' letter-spacing="-2"')
        b += T(28, 476, 20, 'Send me an email ↗', ink, 's') + T(28, 502, 16, 'Designed and built by Suyog Sigdel, Kathmandu', ink)
        save('closing-%s-m' % th, w, h, b + (rim(w, h) if P['night'] else ''), 'Write to me', defs=d)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in (hero, nav, posters, covers, route, skills, badges, post, closing): f()
