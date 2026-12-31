"""Wide-screen (Mac) extras for the Night Court: full-window picture + a field of stars. Used by build.py."""
import random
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
    return (f'<div id="stStars" aria-hidden="true"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
            f'<g fill="#fff">{body}</g></svg></div>')
NIGHT = ':not([data-court=spring]):not([data-court=summer]):not([data-court=winter])'
CSS = ('#stStars{display:none}'
       '@media (min-width:820px){'
       f'html{NIGHT}{{background:#05060f url(/theme/night-wide.jpg) center 30%/cover fixed!important}}'
       f'html{NIGHT}::before{{content:"";position:fixed;inset:0;z-index:-2;pointer-events:none;'
       'background:radial-gradient(ellipse 60% 80% at 50% 45%,rgba(4,5,20,.38),rgba(4,5,20,.12) 70%),linear-gradient(180deg,rgba(4,5,20,.25),rgba(4,5,20,0) 30%,rgba(4,5,20,.35))}'
       f'html{NIGHT} body{{background:transparent!important}}'
       f'html body{NIGHT} #sky,html body{NIGHT} #starfield{{display:none!important}}'
       f'html body{NIGHT} #stStars{{display:block;position:fixed;inset:0;z-index:-1;pointer-events:none}}'
       '#stStars svg{width:100%;height:100%;display:block}'
       '#stStars .sp{filter:drop-shadow(0 0 3px rgba(220,225,255,.9))}'
       '#stStars circle{filter:drop-shadow(0 0 1.5px rgba(255,255,255,.8))}'
       '#stStars .tw{animation:sttw 4s ease-in-out infinite}#stStars .tw1{animation-duration:5.5s;animation-delay:-1s}'
       '#stStars .tw2{animation-duration:3.6s;animation-delay:-2.2s}#stStars .tw3{animation-duration:6.4s;animation-delay:-3s}'
       '@keyframes sttw{0%,100%{opacity:1}50%{opacity:.35}}'
       'body[data-anim=off] #stStars .tw{animation:none}'
       '@media (prefers-reduced-motion:reduce){#stStars .tw{animation:none}}'
       '}')
