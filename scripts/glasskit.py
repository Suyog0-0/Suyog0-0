"""Card helpers for the stats graphic. Colours and fonts match scripts/render_house.py: cream by day, lamplight by night."""
import base64, html, os
from icons_ph import PH

SANS = "D,-apple-system,BlinkMacSystemFont,'SF Pro Text','Inter','Segoe UI',system-ui,'Helvetica Neue',Arial,sans-serif"
MONO = "'SF Mono','JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

PAL = {
 'dark':  dict(canvas='#0D1117', surface='#1C1611', surface2='#261D16', border='#433427', border2='#33271D',
               text='#F0E8D4', text2='#D3C7AE', muted='#B8AA90', icon='#D3C7AE',
               hue_blue='#7FB7C4', hue_teal='#8DBB93', hue_amber='#F1BE4B', hue_violet='#F0935B'),
 'light': dict(canvas='#FFFFFF', surface='#FBF4E2', surface2='#FFFFFF', border='#E2D2AE', border2='#EADDBF',
               text='#23170F', text2='#4E3B2D', muted='#6B5845', icon='#4E3B2D',
               hue_blue='#235C6B', hue_teal='#2F6240', hue_amber='#8A5A0A', hue_violet='#9A3F14'),
}

def _font(w):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'DMSans-%s.woff2' % w), 'rb') as f:
        return "@font-face{font-family:D;font-weight:%s;src:url(data:font/woff2;base64,%s)}" % (w, base64.b64encode(f.read()).decode())

def esc(s): return html.escape(str(s), quote=True)
def tw(s, size, bold=False): return len(s) * size * (0.575 if bold else 0.535)

_n = [0]
def uid():
    _n[0] += 1
    return _n[0]

CSS = ("text{font-family:%s}.m{font-family:%s}"
       "@keyframes draw{to{stroke-dashoffset:0}}.draw{animation:draw 1.2s ease-out .15s forwards}"
       "@keyframes ring{0%%{transform:scale(1);opacity:.45}70%%,100%%{transform:scale(2.6);opacity:0}}.ring{transform-box:fill-box;transform-origin:center;animation:ring 4.5s ease-out infinite}"
       "@media (prefers-reduced-motion:reduce){.draw{animation:none;stroke-dashoffset:0!important}.ring{animation:none;opacity:0}}") % (SANS, MONO) + _font(600) + _font(800)

def svg(w, h, body, defs=''):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" fill="none"><style>%s</style><defs>%s</defs>%s</svg>') % (w, h, w, h, CSS, defs, body)

def fade(content, delay=0, x=0, y=0):
    """Placed group. It used to fade in, but browsers pause that off screen and the card stayed blank."""
    return '<g transform="translate(%s %s)">%s</g>' % (x, y, content)

def page(wi, hi, P, body, pad=20, defs=''):
    return svg(wi + 2 * pad, hi + 2 * pad, '<g transform="translate(%d %d)">%s</g>' % (pad, pad, body), defs)

def card(x, y, w, h, P, r=16, fill='surface', stroke='border'):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s"/>' % (x + .5, y + .5, w - 1, h - 1, r, P[fill], P[stroke])

def hline(x1, x2, y, P, key='border2'):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s"/>' % (x1, y, x2, y, P[key])

GLYPH_MAP = {'api': 'arrows-left-right', 'shield': 'shield-check', 'gauge': 'gauge', 'responsive': 'devices', 'server': 'hard-drives', 'state': 'graph',
 'sparkle': 'sparkle', 'agile': 'arrows-clockwise', 'key': 'key', 'db': 'database', 'cap': 'graduation-cap', 'flame': 'flame', 'trophy': 'trophy',
 'bars': 'chart-bar', 'heart': 'heart', 'users': 'users-three', 'globe': 'globe-hemisphere-east', 'code': 'code', 'bolt': 'lightning', 'layers': 'stack',
 'cube': 'cube', 'plane': 'airplane-tilt', 'dumbbell': 'barbell', 'palette': 'palette', 'waves': 'waves', 'camera': 'camera', 'paddle': 'ping-pong',
 'mic': 'microphone-stage', 'pin': 'map-pin', 'check': 'check-circle', 'arrow': 'arrow-up-right', 'clock': 'clock', 'award': 'certificate',
 'package': 'package', 'briefcase': 'briefcase', 'rocket': 'rocket-launch', 'medal': 'medal', 'star': 'star', 'seal': 'seal-check', 'calendar': 'calendar-check',
 'terminal': 'terminal-window', 'branch': 'git-branch', 'coffee': 'coffee', 'layout': 'layout'}

def glyph(name, x, y, size, color):
    inner = PH[GLYPH_MAP.get(name, name)].replace('opacity="0.2"', 'opacity="0.3"')
    return '<svg x="%s" y="%s" width="%s" height="%s" viewBox="0 0 256 256" fill="%s">%s</svg>' % (x, y, size, size, color, inner)

def tile(x, y, size, name, P, hue=None):
    """Icon tile. Neutral by default; `hue` (blue/teal/green/amber/violet/rose) adds a restrained tinted treatment for items that deserve emphasis."""
    r = size * .28
    if hue:
        c = P['hue_' + hue]
        g = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" fill-opacity="%s"/><rect x="%s" y="%s" width="%s" height="%s" rx="%s" stroke="%s" stroke-opacity=".38"/>' % (x + .5, y + .5, size - 1, size - 1, r, c, .16 if P['canvas'] == '#0D1117' else .10, x + .5, y + .5, size - 1, size - 1, r, c)
    else:
        c = P['icon']
        g = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s"/>' % (x + .5, y + .5, size - 1, size - 1, r, P['surface2'], P['border'])
    return g + glyph(name, x + size * .22, y + size * .22, size * .56, c)
