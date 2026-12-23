#!/usr/bin/env python3
"""Draw every README graphic in assets/house/. Run from anywhere: python3 scripts/render_house.py

The README is the outside of the house at suyogsigdel.com.np: day in GitHub's light theme, night in its dark theme.
"-m" files are the narrow compositions for phones and tablets. Standard library only."""
import base64, math, os, random
from icons_ph import PH

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets', 'house')

def b64(*path):
    with open(os.path.join(HERE, *path), 'rb') as f: return base64.b64encode(f.read()).decode()

FONTS = {k: '@font-face{font-family:%s;font-weight:%s;src:url(data:font/woff2;base64,%s)}' % (fam, w, b64('fonts', f)) for k, fam, w, f in (
    ('r', 'D', 400, 'DMSans-400.woff2'), ('s', 'D', 600, 'DMSans-600.woff2'), ('b', 'D', 800, 'DMSans-800.woff2'), ('m', 'M', 500, 'DMMono-500.woff2'))}
CLS = {'r': '.r{font:400 1px D,system-ui,sans-serif}', 's': '.s{font:600 1px D,system-ui,sans-serif}',
       'b': '.b{font:800 1px D,system-ui,sans-serif}', 'm': '.m{font:500 1px M,ui-monospace,monospace}'}

NIGHT = dict(sky=('#0A0C16', '#1B1D33'), far='#262A45', snow='#4A5072', hill='#151A2A', hill2='#0F1420', ground='#0B110E', ground2='#111A14',
             wall='#4A3122', mortar='#3B271B', roof='#33221A', roof2='#432E23', frame='#1A120D', pane='#FFC04A', pane2='#FFE7AE', trim='#6B452C',
             door='#4A2C1B', text='#F0E8D4', soft='#C9BDA3', accent='#F0935B', path='#8C7A4C', night=True)
DAY = dict(sky=('#CFE3E8', '#F9EBD2'), far='#A9BFC9', snow='#FFFFFF', hill='#8FAE94', hill2='#6E9474', ground='#4A6F50', ground2='#416347',
           wall='#C8714A', mortar='#B5623E', roof='#5B3828', roof2='#6B4433', frame='#3E261B', pane='#A9CDD6', pane2='#D9ECEF', trim='#E9D2B0',
           door='#2F5D50', text='#23170F', soft='#4E3B2D', accent='#9A3F14', path='#E8D3A6', night=False)
FLAGS = ('#3F74B5', '#F4EFE3', '#C93A32', '#3F8F5B', '#EDB63C')

def T(x, y, size, s, fill, f='r', anchor='', extra=''):
    a = ' text-anchor="%s"' % anchor if anchor else ''
    return '<text class="%s" x="%s" y="%s" style="font-size:%spx" fill="%s"%s%s>%s</text>' % (f, x, y, size, fill, a, extra, s.replace('&', '&amp;'))

def lines(x, y, size, rows, fill, f='r', lead=1.4, anchor=''):
    return ''.join(T(x, round(y + i * size * lead, 1), size, r, fill, f, anchor) for i, r in enumerate(rows))

def R(x, y, w, h, fill, r=0, extra=''): return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" %s/>' % (x, y, w, h, r, fill, extra)
def G(x, y, body, s=1, rot=0): return '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (x, y, rot, s, body)
def icon(name, x, y, size, fill): return '<svg x="%s" y="%s" width="%s" height="%s" viewBox="0 0 256 256" fill="%s">%s</svg>' % (x, y, size, size, fill, PH[name])

def save(name, w, h, body, title, r=18, defs='', css=''):
    used = [k for k in 'rsbm' if 'class="%s"' % k in body]
    style = ''.join(FONTS[k] + CLS[k] for k in used) + css
    clip = '<clipPath id="frame"><rect width="%s" height="%s" rx="%s"/></clipPath>' % (w, h, r)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" viewBox="0 0 %s %s" role="img"><title>%s</title><style>%s</style><defs>%s%s</defs>%s</svg>'
           % (w, h, w, h, title, style, clip, defs, '<g clip-path="url(#frame)">%s</g>' % body if r else body))
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f: f.write(svg)

def tile(name, w, h, body, title, i, n, gap=10, r=14, defs=''):
    """One of n images that share a row. Each keeps its own edges, because joined slices show seams at fractional widths."""
    defs += '<clipPath id="card"><rect width="%s" height="%s" rx="%s"/></clipPath>' % (w, h, r)
    save(name, w + gap, h, G(round(i * gap / (n - 1), 2), 0, '<g clip-path="url(#card)">%s</g>' % body), title, 0, defs)

# ---------------------------------------------------------------- the world

def sky(w, h, P, stars=.55):
    rnd = random.Random(7)
    d = '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % P['sky']
    d += '<radialGradient id="glow"><stop stop-color="#FFC04A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC04A" stop-opacity="0"/></radialGradient>'
    d += '<linearGradient id="pane" x1="0" y1="0" x2="0" y2="1"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (P['pane2'], P['pane'])
    b = R(0, 0, w, h, 'url(#sky)')
    if P['night']:
        for _ in range(int(w * h * stars / 2860)):
            b += '<circle cx="%d" cy="%d" r="%.1f" fill="#F0E8D4" opacity="%.2f"/>' % (rnd.randrange(w), rnd.randrange(int(h * stars)), rnd.choice((.7, .9, 1.3)), rnd.uniform(.35, .9))
    return b, d

def moon(x, y, r, P):
    if P['night']:
        return '<circle cx="%s" cy="%s" r="%s" fill="#F0E8D4" opacity=".07"/><circle cx="%s" cy="%s" r="%s" fill="#EADFBE"/><circle cx="%s" cy="%s" r="%s" fill="#D8CBA4"/><circle cx="%s" cy="%s" r="%s" fill="#D8CBA4"/>' % (
            x, y, r * 1.7, x, y, r, x - r * .3, y - r * .2, r * .2, x + r * .3, y + r * .35, r * .13)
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

def window(x, y, w, h, P, cls=''):
    b = '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#glow)"/>' % (x + w / 2, y + h / 2, w * 1.25, h * 1.1) if P['night'] else ''
    b += R(x - 5, y - 5, w + 10, h + 10, P['frame'], 2) + R(x, y, w, h, 'url(#pane)')
    if P['night']: b += '<path d="M%s %s h%s q-2 %s -%s %s h-%sZ M%s %s h-%s q2 %s %s %s h%sZ" fill="#E8943C" opacity=".55"/>' % (
        x, y, w * .3, h * .6, w * .18, h, w * .12, x + w, y, w * .3, h * .6, w * .18, h, w * .12)
    else: b += '<path d="M%s %s l%s -%s h%s l-%s %sZ" fill="#fff" opacity=".45"/>' % (x + w * .1, y + h * .8, w * .5, h * .7, w * .2, w * .5, h * .7)
    b += R(x + w / 2 - 1.5, y, 3, h, P['frame']) + R(x, y + h * .45, w, 3, P['frame']) + R(x - 9, y + h + 5, w + 18, 6, P['trim'], 1)
    return '<g class="%s">%s</g>' % (cls, b) if cls else b

def house(P):
    """The house from suyogsigdel.com.np. Origin: centre of the doorstep. About 350 wide, 262 tall."""
    b = R(66, -232, 26, 74, P['roof2']) + R(62, -238, 34, 8, P['roof'])
    b += R(-150, -136, 300, 136, P['wall'])
    for r in range(9):
        y = -128 + r * 15
        b += '<path d="M-150 %s H150" stroke="%s" stroke-width="1.2"/>' % (y, P['mortar'])
        b += ''.join('<path d="M%s %s v%s" stroke="%s" stroke-width="1.2"/>' % (x, y, min(15, -y), P['mortar']) for x in range(-138 + (r % 2) * 13, 150, 26))
    b += '<path d="M-178 -130 L0 -246 L178 -130Z" fill="%s"/>' % P['roof']
    b += ''.join('<path d="M%.0f %d H%.0f" stroke="%s" stroke-width="2"/>' % (-(246 + y) * 1.534 + 6, y, (246 + y) * 1.534 - 6, P['roof2']) for y in range(-222, -134, 16))
    b += R(-180, -134, 360, 8, P['roof2'], 1)
    b += ('<circle cy="-172" r="34" fill="url(#glow)"/>' if P['night'] else '') + '<path d="M-14 -158 v-16 a14 14 0 0 1 28 0 v16Z" fill="url(#pane)" stroke="%s" stroke-width="4"/>' % P['frame']
    b += window(-124, -94, 62, 62, P, 'w1') + window(62, -94, 62, 62, P, 'w2')
    b += R(-30, -98, 60, 98, P['frame'], 2) + R(-25, -93, 50, 93, P['door']) + R(-17, -84, 34, 34, P['frame'], 1) + R(-17, -42, 34, 32, P['frame'], 1)
    b += '<circle cy="-67" r="10" fill="none" stroke="#4E8A55" stroke-width="5"/><circle cx="17" cy="-46" r="2.6" fill="#EDB63C"/>'
    b += ('<circle cy="-112" r="22" fill="url(#glow)"/>' if P['night'] else '') + R(-3, -117, 6, 11, '#FFE7AE' if P['night'] else P['trim'], 3)
    for x in (-128, 58): b += R(x, -29, 70, 7, '#4E8A55', 3)
    for x in (-118, -104, -90, -76, 68, 82, 96, 110): b += '<circle cx="%s" cy="-30" r="4.2" fill="%s"/>' % (x, ('#E8834A', '#EDB63C', '#C93A32', '#E9A7A0')[abs(x) // 14 % 4])
    return b + R(-42, -5, 84, 8, P['trim'], 1) + R(-50, 2, 100, 7, P['frame'], 1)

def garden(w, y, h, P, px, spread=1.0, fade=0):
    """fade: y where the path has melted into the lawn, so a caption below it stays readable."""
    b = '<path d="M0 %s Q%s %s %s %s V%s H0Z" fill="%s"/>' % (y + 6, w / 2, y - 8, w, y + 4, h, P['ground2' if fade else 'ground'])
    if fade: b += '<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="%s" x2="0" y2="%s"><stop offset=".55" stop-color="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>' % (y + 6, fade, P['path'], P['path'])
    b += '<path d="M%s %s h26 Q%s %s %s %s H%s Q%s %s %s %sZ" fill="%s"/>' % (
        px - 13, y + 4, px + 20, y + (h - y) * .5, px + 70 * spread, h, px - 60 * spread, px - 14, y + (h - y) * .5, px - 13, y + 4, 'url(#fade)' if fade else P['path'])
    return b

def mailbox(P, open_=True):
    c = '#C0502A'
    b = R(-4, -70, 8, 70, P['frame'] if not P['night'] else '#5A3D29')
    b += '<path d="M-34 -70 v-22 a17 17 0 0 1 17 -17 h34 a17 17 0 0 1 17 17 v22Z" fill="%s"/><path d="M-34 -70 v-22 a17 17 0 0 1 34 0 v22Z" fill="#8E3517"/>' % c
    if open_: b += '<g transform="rotate(-8 -17 -92)">' + R(-38, -106, 34, 23, '#F6EEDB', 1) + '<path d="M-38 -106 l17 13 l17 -13" stroke="#B49C78" stroke-width="1.6" fill="none"/></g>'
    return b + R(22, -122, 4, 32, '#EDB63C') + R(22, -122, 17, 11, '#EDB63C')

LIGHTS = '@media (prefers-reduced-motion:no-preference){@keyframes on{0%,40%{opacity:.25}55%{opacity:.9}62%{opacity:.4}100%{opacity:1}}.w1{animation:on 1.6s .2s both}.w2{animation:on 1.6s .9s both}}'

def hero():
    for th, P in (('day', DAY), ('night', NIGHT)):
        hi = 'Kathmandu, after dark' if P['night'] else 'Kathmandu, by daylight'
        ttl = 'Suyog Sigdel, full stack developer and UI/UX designer in Kathmandu'
        w, h = 846, 440; b, d = sky(w, h, P)
        b += moon(420, 84, 26, P) + mountains(w, 350, 122, P) + garden(w, 352, h, P, 640) + flags(-6, 268, 480, 232, 20, 24, 12) + G(640, 362, house(P), 1.02)
        b += T(48, 72, 17, hi, P['accent'], 'm') + T(43, 146, 80, 'Suyog', P['text'], 'b', extra=' letter-spacing="-3"') + T(43, 220, 80, 'Sigdel', P['text'], 'b', extra=' letter-spacing="-3"')
        # Text sits on the lawn, below the flags, where contrast is steady in both themes.
        ink = '#F0E8D4' if P['night'] else '#FFFFFF'
        b += T(48, 392, 23, 'Full stack developer and UI/UX designer', ink, 's') + T(48, 419, 18, 'From the Figma file to the API behind it.', ink)
        save('hero-' + th, w, h, b, ttl, defs=d, css=LIGHTS if P['night'] else '')
        w, h = 400, 520; b, d = sky(w, h, P)
        b += moon(338, 62, 22, P) + mountains(w, 398, 120, P) + garden(w, 400, h, P, 214, .8, 456) + flags(-6, 204, 406, 188, 30, 20, 13) + G(214, 412, house(P), .84)
        b += T(28, 50, 17, hi, P['accent'], 'm') + T(25, 110, 60, 'Suyog', P['text'], 'b', extra=' letter-spacing="-2"') + T(25, 166, 60, 'Sigdel', P['text'], 'b', extra=' letter-spacing="-2"')
        b += T(28, 474, 19, 'Full stack developer, UI/UX designer', ink, 's') + T(28, 500, 17, 'From the Figma file to the API behind it.', ink)
        save('hero-%s-m' % th, w, h, b, ttl, defs=d, css=LIGHTS if P['night'] else '')

def nav():
    items = (('projects', 'Projects', None), ('work', 'Work', None), ('skills', 'Skills', 'desktop'), ('education', 'Education', 'books'), ('hello', 'Say hi', 'envelope-simple'))
    c = '#3A2212'
    art = {'projects': '<path d="M52 23 L60 17 L68 23" stroke="%s" stroke-width="2" fill="none"/><rect x="39" y="24" width="42" height="36" rx="2" fill="none" stroke="%s" stroke-width="4"/><path d="M44 55 l10 -14 l7 8 l6 -6 l9 12Z" fill="%s"/><circle cx="69" cy="34" r="3.5" fill="%s"/>' % (c, c, c, c),
           'work': '<path d="M46 65 V21 h28 v44 M39 65 h42" stroke="%s" stroke-width="4" fill="none"/>' % c + R(52, 28, 16, 12, c, 1) + R(52, 45, 16, 15, c, 1) + '<circle cx="70" cy="43" r="2" fill="%s"/>' % c}
    for th, P in (('day', DAY), ('night', NIGHT)):
        for i, (k, label, ic) in enumerate(items):
            _, d = sky(120, 114, P)
            b = R(0, 0, 120, 114, P['wall'])
            for r in range(9):
                b += '<path d="M0 %s H120" stroke="%s"/>' % (r * 15, P['mortar']) + ''.join('<path d="M%s %s v15" stroke="%s"/>' % (x, r * 15, P['mortar']) for x in range(2 + r % 2 * 12, 120, 24))
            if P['night']: b += '<ellipse cx="60" cy="42" rx="60" ry="50" fill="url(#glow)"/>'
            b += R(18, 12, 84, 62, P['frame'], 2) + R(23, 17, 74, 52, 'url(#pane)') + (icon(ic, 39, 22, 42, '#3A2212') if ic else art[k]) + R(12, 74, 96, 6, P['trim'], 1)
            b += R(0, 84, 120, 30, P['frame']) + T(60, 107, 22.5, label, '#F6EEDB', 's', 'middle')
            tile('nav-%s-%s' % (k, th), 120, 114, b, label, i, 5, 7, 11, d)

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
    url = lambda x, y, s, c, size=17: T(x, y, size, s + ' ↗', c, 'm')
    # Caffeinated Chaos: coffee and cream, medal pinned over the screenshot.
    bg, ink = '#2B1D14', '#F6EEDB'
    b = R(0, 0, 846, 380, bg) + shot('caffeinated', 396, 56, 410, 284, iw=560) + medal(776)
    b += T(44, 74, 16, 'Hackathon winner, 2026', '#F1BE4B', 'm') + lines(42, 134, 50, ('Caffeinated', 'Chaos'), ink, 'b', 1.0)
    b += lines(44, 232, 19, ('A research hub for Islington', 'College. First of 38 teams, built', 'by a team I led.'), '#E2D3B8') + url(44, 342, 'Visit the site', '#F1BE4B')
    save('poster-caffeinated', 846, 380, b, 'Caffeinated Chaos')
    b = R(0, 0, 400, 500, bg) + shot('caffeinated', 28, 284, 344, 188, iw=420) + medal(330)
    b += T(28, 50, 16, 'Hackathon winner, 2026', '#F1BE4B', 'm') + lines(26, 98, 42, ('Caffeinated', 'Chaos'), ink, 'b', 1.0)
    b += lines(28, 178, 18, ('A research hub for Islington College.', 'First of 38 teams, built', 'by a team I led.'), '#E2D3B8') + url(28, 262, 'Visit the site', '#F1BE4B', 16)
    save('poster-caffeinated-m', 400, 500, b, 'Caffeinated Chaos')
    # Verity: its own yellow and teal, with the tally marks it uses to count rows.
    bg, ink = '#FFD54A', '#0B3338'
    tally = lambda x, y, n, h=26: ''.join('<path d="M%s %s v%s" stroke="%s" stroke-width="3"/>' % (x + i * 8, y, h, '#C0392B' if i in (n - 5, n - 4) else ink) for i in range(n))
    b = R(0, 0, 846, 340, bg) + shot('verity', 404, 48, 402, 252, iw=560) + T(44, 66, 16, 'AI data platform', ink, 'm') + T(42, 130, 60, 'Verity', ink, 'b')
    b += lines(44, 170, 19, ('Cleans messy insurance files,', 'shows what changed in every row,', 'and answers questions about them.'), ink) + tally(46, 250, 40) + url(44, 308, 'Visit the site', ink)
    save('poster-verity', 846, 340, b, 'Verity')
    b = R(0, 0, 400, 460, bg) + shot('verity', 28, 246, 344, 186, iw=420) + T(28, 48, 16, 'AI data platform', ink, 'm') + T(26, 104, 54, 'Verity', ink, 'b')
    b += lines(28, 140, 18, ('Cleans messy insurance files, shows', 'what changed in every row, and', 'answers questions about them.'), ink) + url(28, 225, 'Visit the site', ink, 16)
    save('poster-verity-m', 400, 460, b, 'Verity')
    # FORELUME: Kathmandu's ridge line at night, picture first.
    P = NIGHT; ink = '#F0E8D4'
    b, d = sky(846, 340, P, .13); b += mountains(846, 330, 110, P) + shot('forelume', 40, 44, 390, 320, ring='#fff')
    b += T(474, 66, 16, 'Weather, checked', '#FFC98A', 'm') + T(472, 128, 54, 'FORELUME', ink, 'b', extra=' letter-spacing="-1"')
    b += lines(474, 168, 19, ('Three forecast models, scored against', 'what Kathmandu’s airport actually', 'recorded.'), '#D9CFB8') + url(474, 308, 'Visit the site', '#FFC98A')
    save('poster-forelume', 846, 340, b, 'FORELUME', defs=d)
    b, d = sky(400, 460, P, .07); b += mountains(400, 450, 90, P) + shot('forelume', 28, 246, 420, 236, ring='#fff')
    b += T(28, 48, 16, 'Weather, checked', '#FFC98A', 'm') + T(26, 102, 50, 'FORELUME', ink, 'b', extra=' letter-spacing="-1"') + lines(28, 140, 18, ('Three forecast models, scored against', 'what Kathmandu’s airport actually', 'recorded.'), '#D9CFB8') + url(28, 225, 'Visit the site', '#FFC98A', 16)
    save('poster-forelume-m', 400, 460, b, 'FORELUME', defs=d)
    # FinLaya: its ember orange.
    bg, ink = '#F0803C', '#211006'
    b = R(0, 0, 846, 340, bg) + shot('finlaya', 462, 44, 340, 327) + T(44, 66, 16, 'Final year project', ink, 'm') + T(42, 130, 60, 'FinLaya', ink, 'b')
    b += lines(44, 170, 19, ('Splits a salary across budgets,', 'tracks loans and savings goals,', 'and sends budget alerts.'), ink) + url(44, 308, 'Visit the site', ink)
    save('poster-finlaya', 846, 340, b, 'FinLaya')
    b = R(0, 0, 400, 460, bg) + shot('finlaya', 28, 246, 344, 331, dy=92) + T(28, 48, 16, 'Final year project', ink, 'm') + T(26, 104, 54, 'FinLaya', ink, 'b')
    b += lines(28, 140, 18, ('Splits a salary across budgets,', 'tracks loans and savings goals, and', 'sends budget alerts.'), ink) + url(28, 225, 'Visit the site', ink, 16)
    save('poster-finlaya-m', 400, 460, b, 'FinLaya')
    # DajuVai: two phone screens on a green table, tilted like prints.
    bg, ink = '#1F4D3D', '#F6EEDB'
    b = R(0, 0, 846, 340, bg) + shot('dajuvai-2', 610, 44, 236, 280, 16, 7) + shot('dajuvai-1', 420, 66, 236, 280, 16, -6)
    b += T(44, 66, 16, 'Interface design', '#F1BE4B', 'm') + T(42, 130, 60, 'DajuVai', ink, 'b')
    b += lines(44, 170, 19, ('A full e-commerce design in Figma,', 'from the first screen to a clickable', 'prototype.'), '#DCE5D6') + url(44, 308, 'Open the prototype', '#F1BE4B')
    save('poster-dajuvai', 846, 340, b, 'DajuVai')
    b = R(0, 0, 400, 460, bg) + shot('dajuvai-2', 216, 252, 190, 226, 14, 6) + shot('dajuvai-1', 32, 270, 190, 226, 14, -6)
    b += T(28, 48, 16, 'Interface design', '#F1BE4B', 'm') + T(26, 104, 54, 'DajuVai', ink, 'b') + lines(28, 140, 18, ('A full e-commerce design in Figma,', 'from the first screen to a clickable', 'prototype.'), '#DCE5D6') + url(28, 225, 'Open the prototype', '#F1BE4B', 16)
    save('poster-dajuvai-m', 400, 460, b, 'DajuVai')

def covers():
    """Three smaller covers that sit side by side at any width."""
    ink = '#F6EEDB'
    b = R(0, 0, 270, 330, '#7A1420') + shot('renu', 24, 30, 330, 163) + lines(22, 250, 36, ('Renu Dahal', 'portfolio'), ink, 'b', 1.08)
    tile('cover-renu', 270, 330, b, 'Renu Dahal portfolio', 1, 3)
    aw = ''.join('<path d="M%s 40 h37 v66 a18.5 18.5 0 0 1 -37 0Z" fill="%s"/>' % (24 + i * 37, ('#F6EEDB', '#D9503F')[i % 2]) for i in range(6))
    b = R(0, 0, 270, 330, '#2F5D50') + R(36, 96, 198, 98, '#1C3B32') + R(50, 122, 60, 72, '#D8B98A', 2) + R(55, 127, 50, 67, '#F1BE4B', 1) + R(62, 134, 36, 30, '#A9CDD6', 1) + '<circle cx="98" cy="172" r="3" fill="#3A2212"/>' + \
        R(124, 122, 98, 58, '#D8B98A', 2) + R(129, 127, 88, 48, '#A9CDD6') + R(136, 153, 18, 22, '#B4552D', 1) + R(158, 145, 14, 30, '#F6EEDB', 1) + '<path d="M182 151 l7 -8 l5 4 l5 -4 l7 8 l-5 5 v19 h-14 v-19Z" fill="#8E2F2A"/>' + R(24, 30, 222, 12, '#1C3B32') + aw + R(24, 194, 222, 8, '#D8B98A')
    b += lines(22, 250, 36, ('De Aastha', 'Store'), ink, 'b', 1.08)
    tile('cover-aastha', 270, 330, b, 'De Aastha Store', 0, 3)
    sq = ''.join(R(x * 90, y * 90, 90, 90, ('#8A5A3A', '#D8B98A')[(x + y) % 2]) for x in range(3) for y in range(3))
    pawn = lambda x, y, c: G(x, y, '<path d="M-26 0 h52 v-9 h-7 q-8 -20 -9 -42 h7 v-8 h-34 v8 h7 q-1 22 -9 42 h-7Z" fill="%s"/><circle cy="-73" r="16" fill="%s"/>' % (c, c))
    b = R(0, 0, 270, 330, '#33241A') + sq + G(222, 84, pawn(0, 0, '#1B110A'), .82) + G(135, 174, pawn(0, 0, ink), .9) + R(0, 206, 270, 124, '#33241A') + lines(22, 250, 36, ('Chess', 'in Flutter'), ink, 'b', 1.08)
    tile('cover-chess', 270, 330, b, 'Chess in Flutter', 2, 3)

# ---------------------------------------------------------------- indoors

def hallway():
    wall, floor, ink, soft = '#243B33', '#6B452C', '#F6EEDB', '#D3DCCB'
    doors = (('2021–23', '10+2 Science', 'Pathshala Nepal', 'Foundation', '#8A5A3A'), ('2023–26', 'BSc Computing', 'First Class,', 'Islington College', '#2F6B7A'),
             ('2025', 'Internship', 'Full stack, at', 'Leaflet Digital', '#B4552D'), ('2026', 'Hackathon', 'First of 38 teams', 'at Islington', '#C28A2A'))
    def door(x, y, c, s=1, ajar=False):
        g = R(-37, -132, 74, 132, '#17261F', 2)
        g += ('<path d="M-31 -126 h62 v126 h-62Z" fill="#FFE7AE"/><path d="M-31 -126 l22 10 v128 l-22 -12Z" fill="%s"/><path d="M-9 0 L31 0 L46 34 L-5 34Z" fill="#FFE7AE" opacity=".35"/>' % c) if ajar else (
            R(-31, -126, 62, 126, c) + ''.join(R(px, py, 22, h, '#000', 1, 'opacity=".2"') for px in (-25, 3) for py, h in ((-118, 44), (-64, 54))) + '<circle cx="24" cy="-64" r="3" fill="#F1BE4B"/>')
        return G(x, y, g, s)
    b = R(0, 0, 846, 370, wall) + ''.join(R(x, 0, 1, 212, '#fff', 0, 'opacity=".05"') for x in range(20, 846, 28)) + R(0, 212, 846, 8, '#17261F') + R(0, 220, 846, 34, floor) + R(0, 254, 846, 116, '#17261F')
    for i, (yr, t, l1, l2, c) in enumerate(doors):
        x = 92 + i * 166
        b += T(x, 58, 24, yr, '#F1BE4B', 'm', 'middle') + door(x, 220, c) + T(x, 288, 20, t, ink, 's', 'middle') + lines(x, 314, 17, (l1, l2), soft, 'r', 1.35, 'middle')
    b += T(756, 58, 24, 'Next', '#F1BE4B', 'm', 'middle') + door(756, 220, '#7A3B22', 1, True) + T(756, 288, 20, 'Still open', ink, 's', 'middle')
    save('hallway', 846, 370, b, 'Hallway timeline')
    b = R(0, 0, 400, 640, wall)
    rows = doors + (('Next', 'Still open', '', '', '#7A3B22'),)
    for i, (yr, t, l1, l2, c) in enumerate(rows):
        y = 118 + i * 125
        b += R(0, y, 400, 7, floor) + door(66, y, c, .74, i == 4) + T(120, y - 68, 18, yr, '#F1BE4B', 'm') + T(120, y - 40, 24, t, ink, 's') + T(120, y - 14, 17, (l1 + ' ' + l2).strip(), soft)
    save('hallway-m', 400, 640, b, 'Hallway timeline')

def skills():
    """A chest of drawers in the workshop: one drawer per area."""
    D = {'Languages': ('#2F6B7A', 'TypeScript, JavaScript,', 'Python, Java, Dart'), 'Frontend': ('#A9552A', 'React, Next.js,', 'Tailwind CSS, shadcn/ui'), 'Backend': ('#3F6B4C', 'Node.js, Express.js,', 'JWT authentication'),
         'Data': ('#8E2F2A', 'PostgreSQL, MongoDB,', 'Supabase'), 'Mobile': ('#4A4E7A', 'Flutter'), 'Design': ('#5B3A54', 'Figma'), 'Cloud and DevOps': ('#7A4E30', 'Docker, GitHub Actions,', 'AWS, Vercel, Render')}
    def drawer(k, x, y, w, h):
        c, *rows = D[k]; pw = len(k) * 10.4 + 24
        g = R(x, y + 3, w, h, '#120B07', 5) + R(x, y, w, h, c, 5) + '<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5"/>' % (x + 6, y + 6, w - 12, h - 12)
        g += R(x + 18, y + 16, pw, 26, '#F5E9CC', 2) + T(x + 18 + pw / 2, y + 34.5, 17, k, '#2A1C12', 'm', 'middle') + lines(x + 19, y + 67, 20, rows, '#FFF6E2', 's', 1.3)
        return g + '<circle cx="%s" cy="%s" r="10" fill="#120B07" opacity=".35"/><circle cx="%s" cy="%s" r="9" fill="#EDB63C"/><circle cx="%s" cy="%s" r="3" fill="#FFF1C4"/>' % (x + w - 30, y + h / 2 + 3, x + w - 30, y + h / 2, x + w - 33, y + h / 2 - 3)
    def desk(w, y):
        """What sits on top: laptop, mug, plant and lamp."""
        b = R(0, 0, w, y, '#243B33') + ''.join(R(x, 0, 1, y, '#fff', 0, 'opacity=".05"') for x in range(20, w, 28))
        b += '<path d="M%s 34 L%s %s H%s Z" fill="#FFE7AE" opacity=".16"/>' % (w - 104, w - 172, y, w - 36) + '<path d="M%s %s V52 L%s 22" stroke="#EDB63C" stroke-width="5" fill="none"/><path d="M%s 14 l34 14 l-6 20 l-46 -18Z" fill="#EDB63C"/>' % (w - 56, y, w - 90, w - 102) + R(w - 78, y - 6, 44, 6, '#B98322', 2)
        b += R(48, y - 70, 104, 64, '#17110C', 5) + R(54, y - 64, 92, 52, '#2F6B7A', 1) + ''.join(R(62 + d, y - 55 + i * 9, l, 4, c, 2) for i, (d, l, c) in enumerate(((0, 34, '#F1BE4B'), (10, 48, '#F6EEDB'), (10, 30, '#F0935B'), (0, 20, '#F1BE4B')))) + R(34, y - 6, 132, 6, '#8A7A66', 3)
        b += R(188, y - 30, 26, 30, '#D9503F', 3) + '<path d="M214 %s h6 a7 7 0 0 1 0 15 h-6" stroke="#D9503F" stroke-width="4" fill="none"/>' % (y - 24)
        if w > 500: b += '<path d="M430 %s l-7 -26 h44 l-7 26Z" fill="#B4552D"/>' % y + ''.join('<ellipse cx="445" cy="%s" rx="7" ry="21" fill="%s" transform="rotate(%s 445 %s)"/>' % (y - 44, c, a, y - 26) for a, c in ((-48, '#3F6B4C'), (48, '#3F6B4C'), (-22, '#4E8A55'), (22, '#4E8A55'), (0, '#6BA270')))
        return b
    w, y = 846, 92
    b = desk(w, y) + R(0, y, w, 400, '#3A2417') + R(0, y, w, 10, '#6B452C')
    for k, x, r, dw in (('Languages', 18, 0, 398), ('Frontend', 430, 0, 398), ('Backend', 18, 1, 398), ('Data', 430, 1, 398), ('Mobile', 18, 2, 192), ('Design', 224, 2, 192), ('Cloud and DevOps', 430, 2, 398)): b += drawer(k, x, y + 26 + r * 122, dw, 108)
    save('skills', w, 494, b, 'Skills')
    w = 400; b = desk(w, y) + R(0, y, w, 800, '#3A2417') + R(0, y, w, 10, '#6B452C')
    for k, x, r, dw in (('Languages', 16, 0, 368), ('Frontend', 16, 1, 368), ('Backend', 16, 2, 368), ('Data', 16, 3, 368), ('Cloud and DevOps', 16, 4, 368), ('Mobile', 16, 5, 178), ('Design', 206, 5, 178)): b += drawer(k, x, y + 26 + r * 122, dw, 108)
    save('skills-m', w, 860, b, 'Skills')

def library():
    """Each book is its own linked image, standing on its own length of shelf."""
    books = (('cloud', 'Cloud', 'Foundations', '#A9552A', 262), ('data', 'Data', 'Engineering', '#2F6B7A', 252), ('ml', 'Machine', 'Learning', '#8E2F2A', 266), ('nlp', 'ML for', 'NLP', '#D9A53A', 236),
             ('quest', 'Cloud', 'Quest', '#3F6B4C', 246), ('leapfrog', 'Fullstack', 'Training', '#4A4E7A', 262), ('flutter', 'Flutter', 'and Dart', '#B4552D', 232), ('dsa', 'Data', 'Structures', '#5B3A54', 254))
    pub = ('AWS',) * 5 + ('LF',) + ('IC',) * 2
    def book(i):
        k, a, c, col, h = books[i]; ink = '#23170F' if k in ('nlp',) else '#FFF6E2'; y = 290 - h
        g = R(5, y, 90, h, col, 5) + R(5, y + 14, 90, 4, ink, 0, 'opacity=".55"') + R(5, 238, 90, 3, ink, 0, 'opacity=".55"') + R(5, y, 8, h, '#fff', 4, 'opacity=".12"')
        g += '<g transform="translate(0 228) rotate(-90)">' + T(0, 44, 30, a, ink, 'b') + T(0, 77, 30, c, ink, 'b') + '</g>'
        return g + T(50, 274, 28, pub[i], ink, 'm', 'middle')
    shelf = lambda x, w: R(x, 290, w, 13, '#A06B45', 2) + R(x, 300, w, 8, '#6B452C', 2)
    for i in range(6): save('book-' + books[i][0], 100, 308, book(i) + shelf(1, 98), ' '.join(books[i][1:3]), 0)
    save('book-college', 200, 308, book(6) + G(100, 0, book(7)) + shelf(1, 98) + shelf(101, 98), 'Flutter and Dart, Data Structures', 0)

# ---------------------------------------------------------------- stay curious

def stamps():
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
         + P('M6 44 q5 -5 10 0 M4 58 q5 -5 10 0 M80 34 q5 -5 10 0 M78 70 q5 -5 10 0', st='#D8F0F4', sw=2.5) + P('M24 51 H54', st='#B5744A', sw=13) + R(24, 44.5, 13, 13, '#23170F', 4) + P('M52 47 Q66 28 84 40', st='#B5744A', sw=7) + P('M48 56 L34 70', st='#B5744A', sw=7) + C(66, 51, 9, '#EDB63C')),
        ('Photography', '#4A4E7A', R(0, 0, 102, 102, '#DCDDF0') + P('M51 60 L26 104 M51 60 L76 104 M51 60 V104', st='#5B3828', sw=5) + R(36, 18, 30, 14, '#23170F', 3) + R(14, 27, 74, 46, '#33304A', 6) + R(14, 38, 74, 5, '#E8834A')
         + C(51, 50, 20, '#F6EEDB') + C(51, 50, 16, '#23170F') + C(51, 50, 11, '#3C8294') + P('M43 55 L49 46 L53 52 L56 49 L60 55Z', '#CFE3E8') + C(79, 33, 2.5, '#C93A32')),
        ('Table tennis', '#3F6B4C', R(0, 0, 102, 102, '#D6E6CC') + P('M22 48 H80 L98 88 H4Z', '#2F6B7A', '#fff', 2.5) + P('M51 48 V88', st='#fff', sw=2) + P('M22 84 V102 M80 84 V102', st='#3A2A20', sw=4) + R(9, 54, 84, 13, '#F6EEDB', 0, 'opacity=".75"') + R(9, 52, 84, 3, '#fff')
         + '<g transform="rotate(38 76 34)">' + R(72, 42, 8, 22, '#B98322', 2) + '<ellipse cx="76" cy="30" rx="15" ry="17" fill="#C93A32"/></g>' + C(38, 26, 5, '#E8834A')))
    def stamp(i, rot):
        label, dark, scene = items[i]; w, h, n, m = 124, 156, 8, 10
        holes = ''.join('<circle cx="%.1f" cy="%s" r="4.6"/>' % ((k + .5) * w / n, y) for k in range(n) for y in (0, h)) + ''.join('<circle cx="%s" cy="%.1f" r="4.6"/>' % (x, (k + .5) * h / m) for k in range(m) for x in (0, w))
        g = '<mask id="p%d"><rect width="%d" height="%d" fill="#fff"/><g fill="#000">%s</g></mask><g mask="url(#p%d)">' % (i, w, h, holes, i) + R(0, 0, w, h, '#EFE0BD')
        g += '<clipPath id="s%d"><rect width="102" height="102"/></clipPath><g transform="translate(11 11)" clip-path="url(#s%d)">%s</g>' % (i, i, scene) + R(11, 113, 102, 32, dark)
        # A postmark across one corner, as on used stamps.
        g += '<g fill="none" stroke="#23170F" stroke-width="1.6" opacity=".38"><circle cx="112" cy="10" r="25"/><circle cx="112" cy="10" r="18"/></g></g>'
        return '<g transform="rotate(%s 62 78)">%s</g>' % (rot, g + T(62, 134.5, 16.5 if len(label) < 11 else 15, label, '#FFFFFF', 's', 'middle'))
    rots = (-2.5, 1.5, -1, 2.5, -1.5, 2)
    save('stamps', 846, 184, ''.join(G(12 + i * 139.6, 14, stamp(i, rots[i])) for i in range(6)), 'Six stamps', 0)
    save('stamps-m', 400, 346, ''.join(G(8 + i % 3 * 133, 12 + i // 3 * 170, stamp(i, rots[i]), .95) for i in range(6)), 'Six stamps', 0)

def postcards():
    paper, ink = '#F5E9CC', '#2A1C12'
    def dhading(s=1):
        b = R(3, 6, 404, 262, '#000', 6, 'opacity=".18"') + R(0, 0, 404, 262, paper, 6) + '<clipPath id="pic"><rect x="14" y="14" width="376" height="122"/></clipPath><g clip-path="url(#pic)">' + R(14, 14, 376, 122, '#F6D7A0')
        b += '<circle cx="316" cy="52" r="20" fill="#E8834A"/><path d="M14 104 L84 52 L132 92 L196 40 L268 100 L330 70 L390 104 V136 H14Z" fill="#8FAE94"/><path d="M14 116 Q120 86 220 114 T390 106 V136 H14Z" fill="#4E7A56"/>'
        b += R(150, 84, 104, 40, '#F6EEDB') + '<path d="M142 86 L202 62 L262 86Z" fill="#B4552D"/>' + R(194, 100, 16, 24, '#2F6B7A') + ''.join(R(x, 96, 16, 14, '#2F6B7A') for x in (162, 226)) + flags(8, 34, 142, 85, 6, 8, 9) + '</g>'
        return b + T(18, 168, 21, 'Dhading, 2021', ink, 'b') + lines(18, 194, 16.5, ('Outreach volunteer, Pathshala Nepal', 'Foundation. Games, arts and maths lessons,', 'a fresh coat of paint, donated supplies.'), ink, 'r', 1.36)
    def mun():
        b = R(3, 6, 404, 262, '#000', 6, 'opacity=".18"') + R(0, 0, 404, 262, paper, 6) + '<clipPath id="pic2"><rect x="14" y="14" width="376" height="122"/></clipPath><g clip-path="url(#pic2)">' + R(14, 14, 376, 122, '#2F6B7A')
        b += '<circle cx="202" cy="150" r="104" fill="#3C8294"/>' + ''.join('<ellipse cx="202" cy="150" rx="%s" ry="104" fill="none" stroke="#8FC0C9" stroke-width="1.5"/>' % r for r in (30, 68, 104)) + ''.join('<path d="M%.0f %s Q202 %s %.0f %s" fill="none" stroke="#8FC0C9" stroke-width="1.5"/>' % (202 - q, y, y - 14, 202 + q, y) for y in (84, 116) for q in (math.sqrt(104 ** 2 - (150 - y) ** 2),))
        for i, x in enumerate((30, 82, 134, 240, 292, 344)): b += R(x - 1.5, 74, 3, 62, '#F6EEDB') + '<path d="M%s 76 h30 l-7 9 l7 9 h-30Z" fill="%s"/>' % (x + 1, FLAGS[i % 5])
        return b + '</g>' + T(18, 168, 21, 'Model United Nations, 2022', ink, 'b') + lines(18, 194, 16.5, ('On the organising committee for Pathshala', 'MUN, handling event logistics and delegate', 'proceedings.'), ink, 'r', 1.36)
    save('postcards', 846, 296, G(8, 22, dhading(), 1, -1.6) + G(432, 10, mun(), 1, 1.5), 'Two postcards', 0)
    save('postcards-m', 400, 556, G(6, 14, dhading(), .95, -1.2) + G(8, 284, mun(), .95, 1.2), 'Two postcards', 0)

def closing():
    for th, P in (('day', DAY), ('night', NIGHT)):
        say = 'Leave a note in the mailbox ↗'; by = 'Designed and built by Suyog Sigdel, Kathmandu'
        ink = '#F0E8D4' if P['night'] else '#FFFFFF'
        w, h = 846, 420; b, d = sky(w, h, P)
        b += moon(742, 78, 30, P) + mountains(w, 300, 120, P) + garden(w, 300, h, P, 640, 1.7) + G(640, 306, house(P), .42) + flags(-6, 204, 640, 204, 16, 31, 10, .92) + G(486, 398, mailbox(P), 1.25)
        b += T(44, 136, 92, 'Stay curious', P['text'], 'b', extra=' letter-spacing="-3.5"') + '<circle cx="537" cy="127" r="9" fill="%s"/>' % P['accent']
        b += T(48, 364, 22, say, ink, 's') + T(48, 392, 16, by, ink)
        save('curious-' + th, w, h, b, 'Stay curious', defs=d)
        w, h = 400, 520; b, d = sky(w, h, P)
        b += moon(334, 70, 24, P) + mountains(w, 352, 110, P) + garden(w, 352, h, P, 300, 1, 460) + G(300, 358, house(P), .4) + flags(-6, 218, 300, 261, 9, 14, 11, .84) + G(84, 440, mailbox(P), 1.15)
        b += T(25, 116, 76, 'Stay', P['text'], 'b', extra=' letter-spacing="-3"') + T(25, 186, 76, 'curious', P['text'], 'b', extra=' letter-spacing="-3"') + '<circle cx="275" cy="178" r="8" fill="%s"/>' % P['accent']
        b += T(28, 478, 20, say, ink, 's') + T(28, 503, 16, by, ink)
        save('curious-%s-m' % th, w, h, b, 'Stay curious', defs=d)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in (hero, nav, posters, covers, hallway, skills, library, stamps, postcards, closing): f()
