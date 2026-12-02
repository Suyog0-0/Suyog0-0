"""glasskit v3: a quiet design system for the README graphics.
Flat surfaces, hairline borders, one accent, neutral icons. Every colour is a semantic token that has a dark and a light value."""
import html
from icons_ph import PH

SANS = "-apple-system,BlinkMacSystemFont,'SF Pro Text','Inter','Segoe UI',system-ui,'Helvetica Neue',Arial,sans-serif"
MONO = "'SF Mono','JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# Semantic tokens. Contrast (text on surface): dark text 15:1, text2 7.0:1, muted 5.6:1, accent 6.9:1 | light text 15:1, text2 5.8:1, muted 4.9:1, accent 4.7:1
PAL = {
 'dark':  dict(canvas='#0D1117', surface='#161B22', surface2='#1C2128', border='#30363D', border2='#262C34',
               text='#E6EDF3', text2='#9DA7B3', muted='#8B949E', accent='#58A6FF', accent_op=.13, btn='#1F6FEB',
               success='#3FB950', gold='#D4A72C', icon='#A8B3C0', logo='#B6C0CC',
               hue_blue='#6CB0FF', hue_teal='#4CC2B5', hue_green='#5FBF7A', hue_amber='#E0A93B', hue_violet='#A494F5', hue_rose='#EE7FA0'),
 'light': dict(canvas='#FFFFFF', surface='#F6F8FA', surface2='#FFFFFF', border='#D0D7DE', border2='#E3E8ED',
               text='#1F2328', text2='#59636E', muted='#636C76', accent='#0969DA', accent_op=.09, btn='#0969DA',
               success='#1A7F37', gold='#9A6700', icon='#57606A', logo='#424A53',
               hue_blue='#0B62C8', hue_teal='#0A7A71', hue_green='#1A7F3C', hue_amber='#946200', hue_violet='#6A4FD6', hue_rose='#BC3A63'),
}

def esc(s): return html.escape(str(s), quote=True)
def tw(s, size, bold=False): return len(s) * size * (0.575 if bold else 0.535)

_n = [0]
def uid():
    _n[0] += 1
    return _n[0]

CSS = ("text{font-family:%s}.m{font-family:%s}"
       "@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
       ".in{opacity:0;animation:in .6s ease-out forwards}"
       "@keyframes draw{to{stroke-dashoffset:0}}.draw{animation:draw 1.2s ease-out .15s forwards}"
       "@keyframes ring{0%%{transform:scale(1);opacity:.45}70%%,100%%{transform:scale(2.6);opacity:0}}.ring{transform-box:fill-box;transform-origin:center;animation:ring 4.5s ease-out infinite}"
       "@media (prefers-reduced-motion:reduce){.in{animation:none;opacity:1}.draw{animation:none;stroke-dashoffset:0!important}.ring{animation:none;opacity:0}}") % (SANS, MONO)

def svg(w, h, body, defs=''):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" fill="none"><style>%s</style><defs>%s</defs>%s</svg>') % (w, h, w, h, CSS, defs, body)

def fade(content, delay=0, x=0, y=0):
    """One-time entrance (finite, disabled by prefers-reduced-motion)."""
    return '<g transform="translate(%s %s)"><g class="in" style="animation-delay:%.2fs">%s</g></g>' % (x, y, delay, content)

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
