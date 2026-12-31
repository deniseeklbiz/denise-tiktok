"""Wide-screen (Mac) extras for the Night Court: full-window picture + a field of stars. Used by build.py."""
import random
def sky_svg(seed=21, W=1600, H=420, dots=85, sparks=10):
    """Extra stars over the sky of the wide picture (top of the page only)."""
    r = random.Random(seed); g = {k: [] for k in range(4)}
    for _ in range(dots):
        x, y = r.uniform(0, W), r.uniform(0, H) ** 1.15 / H ** .15   # a few more near the very top
        rad = r.choice([.6, .7, .8, .9, 1.0, 1.1, 1.3, 1.6]); o = round(r.uniform(.5, .95), 2)
        g[r.randrange(4)].append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" opacity="{o}"/>')
    for _ in range(sparks):
        x = r.choice([r.uniform(30, 420), r.uniform(1180, W - 30)])   # keep sparkles off the middle, where the words are
        y = r.uniform(15, H * .7); L = r.uniform(7, 13); h = L * .42; c = L * .07
        g[r.randrange(4)].append(f'<path class="sp" transform="translate({x:.0f} {y:.0f})" d="M0 {-L:.1f}Q{c:.1f} {-c:.1f} {h:.1f} 0Q{c:.1f} {c:.1f} 0 {L:.1f}Q{-c:.1f} {c:.1f} {-h:.1f} 0Q{-c:.1f} {-c:.1f} 0 {-L:.1f}Z"/>')
    body = ''.join(f'<g class="tw tw{k}">{"".join(v)}</g>' for k, v in g.items())
    return f'<svg class="stSky" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMin slice"><g fill="#fff">{body}</g></svg>'

def stars_svg(seed=7):
    r = random.Random(seed); W, H = 1600, 1000
    g = {k: [] for k in range(4)}
    for _ in range(230):                      # tiny dots
        x, y = r.uniform(0, W), r.uniform(0, H); rad = r.choice([.6, .7, .8, .9, 1.0, 1.2, 1.5, 1.8])
        o = round(r.uniform(.45, .95), 2)
        g[r.randrange(4)].append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" opacity="{o}"/>')
    for _ in range(20):                       # thin four-point sparkles, taller than wide
        x, y = r.uniform(20, W - 20), r.uniform(20, H - 20); L = r.uniform(7, 15); h = L * .42; c = L * .07
        g[r.randrange(4)].append(f'<path class="sp" transform="translate({x:.0f} {y:.0f})" d="M0 {-L:.1f}Q{c:.1f} {-c:.1f} {h:.1f} 0Q{c:.1f} {c:.1f} 0 {L:.1f}Q{-c:.1f} {c:.1f} {-h:.1f} 0Q{-c:.1f} {-c:.1f} 0 {-L:.1f}Z"/>')
    body = ''.join(f'<g class="tw tw{k}">{"".join(v)}</g>' for k, v in g.items())
    return ('<div id="stWide" aria-hidden="true">' + sky_svg() + '</div>' + f'<div id="stStars" aria-hidden="true"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
            f'<g fill="#fff">{body}</g></svg></div>')
NIGHT = ':not([data-court=spring]):not([data-court=summer]):not([data-court=winter])'
CSS_T = ('#stStars,#stWide{display:none}'
       '@media (min-width:820px){'
       f'html{NIGHT}{{background:#0a1230!important}}'
       f'html{NIGHT} body{{background:transparent!important}}'
       f'html body{NIGHT} #sky,html body{NIGHT} #starfield{{display:none!important}}'
       # the wide picture: full width at the top of the page, scrolls with it, fades into the page colour (ombre)
       f'html body{NIGHT} #stWide{{display:block;position:absolute;top:0;left:0;right:0;height:max(66.67vw,560px);z-index:-1;pointer-events:none;'
       'background:url(/theme/{WIDE}) center top/cover no-repeat;'
       '-webkit-mask-image:linear-gradient(180deg,#000 0,#000 55%,rgba(0,0,0,.55) 75%,transparent 100%);'
       'mask-image:linear-gradient(180deg,#000 0,#000 55%,rgba(0,0,0,.55) 75%,transparent 100%)}}'
       f'html body{NIGHT} #stWide::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,8,25,.35),rgba(5,8,25,0) 22%)}}'
       f'html body{NIGHT} #stStars{{display:block;position:fixed;inset:0;z-index:-2;pointer-events:none}}'
       '#stStars svg{width:100%;height:100%;display:block}'
       '#stWide .stSky{position:absolute;top:0;left:0;width:100%;height:38%;z-index:1;-webkit-mask-image:linear-gradient(180deg,#000 55%,transparent);mask-image:linear-gradient(180deg,#000 55%,transparent)}'
       '#stWide .sp{filter:drop-shadow(0 0 3px rgba(220,225,255,.9))}#stWide circle{filter:drop-shadow(0 0 1.5px rgba(255,255,255,.8))}'
       '#stWide .tw{animation:sttw 4s ease-in-out infinite}#stWide .tw1{animation-duration:5.5s;animation-delay:-1s}'
       '#stWide .tw2{animation-duration:3.6s;animation-delay:-2.2s}#stWide .tw3{animation-duration:6.4s;animation-delay:-3s}'
       'body[data-anim=off] #stWide .tw{animation:none}@media (prefers-reduced-motion:reduce){#stWide .tw{animation:none}}'
       '#stStars .sp{filter:drop-shadow(0 0 3px rgba(220,225,255,.9))}'
       '#stStars circle{filter:drop-shadow(0 0 1.5px rgba(255,255,255,.8))}'
       '#stStars .tw{animation:sttw 4s ease-in-out infinite}#stStars .tw1{animation-duration:5.5s;animation-delay:-1s}'
       '#stStars .tw2{animation-duration:3.6s;animation-delay:-2.2s}#stStars .tw3{animation-duration:6.4s;animation-delay:-3s}'
       '@keyframes sttw{0%,100%{opacity:1}50%{opacity:.35}}'
       'body[data-anim=off] #stStars .tw{animation:none}'
       '@media (prefers-reduced-motion:reduce){#stStars .tw{animation:none}}'
       '}')

import hashlib, pathlib, shutil
def build_css(root='.'):
    """Copy the wide picture to a name that includes its fingerprint, so browsers never show an old cached copy."""
    src = pathlib.Path(root, 'art/night-wide.jpg'); tag = hashlib.md5(src.read_bytes()).hexdigest()[:8]
    theme = pathlib.Path(root, 'public/theme')
    for old in theme.glob('night-wide*.jpg'): old.unlink()
    name = f'night-wide-{tag}.jpg'; shutil.copyfile(src, theme / name)
    return CSS_T.replace('{WIDE}', name)
