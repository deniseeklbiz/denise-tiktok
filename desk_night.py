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

def roses_html(seed=11, clusters=14):
    """Little bunches of roses down the left and right sides of the page (Spring Court, big screens only).
    Kept out of the middle column where the cards and words are."""
    r = random.Random(seed); out = []
    for i in range(clusters):
        side = 'left' if i % 2 == 0 else 'right'
        f = r.uniform(.12, .78); y = 190 + i * 170 + r.uniform(-50, 50)
        for k in range(r.choice([2, 3, 3])):
            w = r.choice([62, 70, 80]) if k == 0 else r.choice([38, 44, 50])
            dx = 0 if k == 0 else r.uniform(-46, 46); dy = 0 if k == 0 else r.uniform(-34, 38)
            rot = r.uniform(-35, 35); flip = r.choice([1, -1]); blush = ' b' if k and r.random() < .45 else ''
            out.append(f'<i class="r{blush}" style="{side}:calc((50% - 360px) * {f:.2f} + {dx:.0f}px);top:{y + dy:.0f}px;width:{w}px;'
                       f'height:{w * 46 / 58:.0f}px;transform:rotate({rot:.0f}deg) scaleX({flip});z-index:{3 - k}"></i>')
    return '<div id="stRoses" aria-hidden="true">' + ''.join(out) + '</div>'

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
    return ('<div id="stWide" aria-hidden="true">' + sky_svg() + '</div>' + roses_html() + f'<div id="stStars" aria-hidden="true"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
            f'<g fill="#fff">{body}</g></svg></div>')
NIGHT = ':not([data-court=spring]):not([data-court=summer]):not([data-court=winter])'
# Courts that have a wide (Mac) picture. sel = how the page marks that court; ratio = picture width/height;
# bg = page colour the picture fades into; hide = phone-only parts to switch off on a big screen.
# Spring on a big screen: see-through smoky-glass boxes and champagne-gold buttons (chosen Dec 31)
SPRING_GLASS = ':root[data-court=spring]{--bg:rgba(16,11,8,.8)!important;--card:rgba(30,22,16,.72)!important;--line:rgba(236,200,140,.32)!important;--mut:#d9c7a8!important;--ink:#f6ead6!important;--te:#f1dcaa!important;--teS:rgba(241,220,170,.16)!important}html body[data-court=spring] .today,html body[data-court=spring] .card,html body[data-court=spring] .reqbtn,html body[data-court=spring] .cap,html body[data-court=spring] .cap.ok,html body[data-court=spring] .cap.warn,html body[data-court=spring] .cap.bad,html body[data-court=spring] .mitem,html body[data-court=spring] .grp.asap{background:radial-gradient(90% 70% at 100% 0%,rgba(255,220,160,.12),transparent 60%),linear-gradient(180deg,rgba(38,28,20,.62),rgba(16,11,8,.72))!important;border:1px solid rgba(236,200,140,.5)!important;box-shadow:inset 0 0 0 4px rgba(0,0,0,.25),inset 0 0 0 5px rgba(255,220,160,.18),0 12px 34px rgba(0,0,0,.45),0 0 26px rgba(255,200,120,.18)!important}html body[data-court=spring] .streak{background:rgba(16,11,8,.72)!important;border:1px solid rgba(236,200,140,.5)!important}html body[data-court=spring] header .ghost{background:radial-gradient(circle at 50% 30%,rgba(38,28,20,.75),rgba(16,11,8,.85))!important;border:1px solid rgba(236,200,140,.5)!important}html body[data-court=spring] .pri,html body[data-court=spring] .fab,html body[data-court=spring] .tabs button[aria-selected=true],html body[data-court=spring] .slot.on{background:linear-gradient(90deg,#c8a467,#f1dcaa)!important;color:#2a1a0c!important}html body[data-court=spring] .fab2,html body[data-court=spring] .tabs button{background:rgba(16,11,8,.8)!important;border:1px solid rgba(236,200,140,.5)!important;color:#f6ead6!important}html body[data-court=spring] .sheet,html body[data-court=spring] .mpanel{background:linear-gradient(180deg,#2a1f15,#140e09)!important;border-top:1px solid rgba(236,200,140,.4)!important}html body[data-court=spring] .toast{background:#1f1610!important;border:1px solid rgba(236,200,140,.45)!important}html body[data-court=spring] .capH b{color:#f1dcaa!important}html body[data-court=spring] .tabs{background:transparent!important}'
# Dec 31: no roses on the big-screen Spring Court (card-corner roses and the extra rose bunches)
SPRING_NO_ROSES = ''.join(f'html body[data-court=spring] {x}::after{{display:none!important}}' for x in ['.today', '.cap', '.grp.asap']) + 'html body[data-court=spring] #stRoses{display:none!important}'
COURTS = {
    # night: the picture starts a little lower so its moon and three stars sit below the week bar
    'night':  dict(sel=NIGHT, ratio=1.5, bg='#0a1230', hide='#sky,#starfield', shift=150, sky='17,22,46'),
    # spring keeps its roses, petals and vines around the cards (phone size); the sunbeams belong to the phone picture
    'spring': dict(sel='[data-court=spring]', ratio=1.5, bg='linear-gradient(180deg,#3a2c1e 0,#2a2016 1200px,#1f1811 2400px) no-repeat #1f1811',
                   stars=False, top='30,18,22', top_a=.55, raw=SPRING_GLASS + SPRING_NO_ROSES,
                   hide='#skySpring',
                   extra='h1{text-shadow:0 1px 3px rgba(30,15,10,.8),0 0 16px rgba(30,15,10,.6)}.tagline{text-shadow:0 1px 3px rgba(30,15,10,.8),0 0 14px rgba(30,15,10,.6)}'
                         '.sect{filter:drop-shadow(0 1px 1.5px rgba(20,12,8,.95)) drop-shadow(0 0 8px rgba(20,12,8,.8)) drop-shadow(0 0 3px rgba(20,12,8,.9))!important}'),
    # summer keeps its own blue-to-gold page colours, its bubbles and sparkles; no night stars in the daytime
    # summer on a big screen: water fades into a soft butter-cream yellow (chosen Dec 31, option 2)
    'summer': dict(sel='[data-court=summer]', ratio=1.5, bg='linear-gradient(180deg,#d8effc 0,#e6f4ee 60vw,#fff3c8 80vw,#ffe9a0 110vw,#ffdf85 160vw) no-repeat #ffdf85', stars=False, top='8,50,100', top_a=.5,
                   extra='h1{text-shadow:0 1px 3px rgba(8,40,90,.75),0 0 14px rgba(8,40,90,.55)}.tagline{text-shadow:0 1px 3px rgba(8,40,90,.75),0 0 14px rgba(8,40,90,.55)}'
                         '.sect{text-shadow:0 0 6px rgba(255,255,255,.95),0 0 14px rgba(255,255,255,.85)}',
                   hide='#skySummer>img,#skySummer .sstop,#skySummer .ssfade,#skySummer .sspb,#skySummer .smist'),
    'winter': dict(sel='[data-court=winter]', ratio=1671 / 940, bg='#0b1428',
                   hide='#skyWinter>img,#skyWinter .wtop,#skyWinter .wfade,#skyWinter .wpf'),
}
FADE = 'linear-gradient(180deg,#000 0,#000 55%,rgba(0,0,0,.55) 75%,transparent 100%)'
SHARED = ('#stWide .stSky{position:absolute;top:0;left:0;width:100%;height:38%;z-index:1;-webkit-mask-image:linear-gradient(180deg,#000 55%,transparent);mask-image:linear-gradient(180deg,#000 55%,transparent)}'
       '#stStars svg{width:100%;height:100%;display:block}'
       '#stWide .sp,#stStars .sp{filter:drop-shadow(0 0 3px rgba(220,225,255,.9))}#stWide circle,#stStars circle{filter:drop-shadow(0 0 1.5px rgba(255,255,255,.8))}'
       '#stWide .tw,#stStars .tw{animation:sttw 4s ease-in-out infinite}#stWide .tw1,#stStars .tw1{animation-duration:5.5s;animation-delay:-1s}'
       '#stWide .tw2,#stStars .tw2{animation-duration:3.6s;animation-delay:-2.2s}#stWide .tw3,#stStars .tw3{animation-duration:6.4s;animation-delay:-3s}'
       '@keyframes sttw{0%,100%{opacity:1}50%{opacity:.35}}'
       'body[data-anim=off] #stWide .tw,body[data-anim=off] #stStars .tw{animation:none}'
       '@media (prefers-reduced-motion:reduce){#stWide .tw,#stStars .tw{animation:none}}')

def court_css(c, sel, ratio, bg, hide, pic, stars=True, top='5,8,25', top_a=.35, extra='', shift=0, sky=None, raw='', banner='35%'):
    hb = ','.join(f'html body{sel} {x}' for x in hide.split(','))
    return ((f'html{sel}{{background:{bg}!important}}' if bg else '') + f'html{sel} body{{background:transparent!important}}'
            f'{hb}{{display:none!important}}'
            # the wide picture: full width at the top of the page, scrolls with it, fades into the page colour (ombre)
            f'html body{sel} #stWide{{display:block;position:absolute;top:0;left:0;right:0;height:calc(max({100 / ratio:.2f}vw,560px) + {shift}px);z-index:-1;pointer-events:none;'
            + (f'background:linear-gradient(180deg,rgb({sky}) {shift - 10}px,rgba({sky},0) {shift + 70}px) 0 0/100% 100% no-repeat,'
               f'url(/theme/{pic}) center {shift}px/max(100%,{560 * ratio:.0f}px) auto no-repeat,rgb({sky});' if shift else
               f'background:url(/theme/{pic}) center top/cover no-repeat;')
            + f'-webkit-mask-image:{FADE};mask-image:{FADE}}}'
            # website layout (wider screens): the greeting sits on the left and the week bar on the right, so the
            # picture doesn't need pushing down any more
            + (f'@media (min-width:1000px){{html body{sel} #stWide{{height:max({100 / ratio:.2f}vw,560px);background:url(/theme/{pic}) center top/cover no-repeat}}}}' if shift else '')
            + f'html body{sel} #stWide::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba({top},{top_a}),rgba({top},0) 22%)}}'
            + ''.join(f'html body{sel} {r}}}' for r in extra.split('}') if r) + raw

            + (f'html body{sel} #stStars{{display:block;position:fixed;inset:0;z-index:-2;pointer-events:none}}' if stars
               else f'html body{sel} #stWide .stSky{{display:none}}'))

import hashlib, pathlib, shutil
def build_css(root='.'):
    """Copy each wide picture to a name that includes its fingerprint, so browsers never show an old cached copy."""
    theme = pathlib.Path(root, 'public/theme')
    for old in theme.glob('*-wide*.jpg'): old.unlink()
    rose = open(pathlib.Path(root, 'art/rose.uri')).read().strip()
    out = ('#stStars,#stWide,#stRoses{display:none}@media (min-width:820px){' + SHARED
           + 'html body[data-court=spring]{position:relative}'
           + 'html body[data-court=spring] #stRoses{display:block;position:absolute;inset:0;overflow:hidden;z-index:-1;pointer-events:none}'
           + f'#stRoses .r{{position:absolute;background:url("{rose}") center/contain no-repeat;'
           + 'filter:drop-shadow(0 0 7px rgba(215,42,68,.5)) drop-shadow(0 2px 3px rgba(0,0,0,.5))}'
           + '#stRoses .r.b{filter:hue-rotate(-14deg) saturate(.75) brightness(1.35) drop-shadow(0 0 7px rgba(255,160,180,.45)) drop-shadow(0 2px 3px rgba(0,0,0,.45))}')
    for c, o in COURTS.items():
        src = pathlib.Path(root, f'art/{c}-wide.jpg')
        if not src.exists(): continue          # no wide picture yet: that court keeps its phone look on a big screen
        tag = hashlib.md5(src.read_bytes()).hexdigest()[:8]
        name = f'{c}-wide-{tag}.jpg'; shutil.copyfile(src, theme / name)
        out += court_css(c, pic=name, **o)
    return out + '}'
