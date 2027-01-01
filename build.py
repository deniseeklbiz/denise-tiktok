"""Builds public/index.html for the website from the Claude artifact's page (../tracker/index.html).
Run: python3 build.py   (after changing the app, run it again and push)."""
import re, sys, pathlib
from desk_night import stars_svg, build_css
NIGHT_CSS = build_css()
from desk_layout import CSS as LAYOUT_CSS
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '../tracker/index.html')
h = SRC.read_text()
THEMES = {'d33c4d741a1af96cd408582e5beeff39': 'night', 'fe252caa366220aaa0b46182b9cf1852': 'spring',
          'fb35c3a4569e0cc8ce85fbcaaff7f01d': 'summer', '9e63132d730ffb3a26ea011e7aed5100': 'winter'}
for k, v in THEMES.items():
    assert f'/_blob/{k}' in h, k
    h = h.replace(f'/_blob/{k}', f'/theme/{v}.jpg')
h = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', h)
head = ('<link rel="manifest" href="/manifest.webmanifest">\n<link rel="icon" href="/favicon.png">\n'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
        '<meta name="apple-mobile-web-app-title" content="Samples">\n<meta name="theme-color" content="#090a22">\n'
        '<meta name="robots" content="noindex,nofollow">\n'
        '<style id="st-site">#shareBtn{display:none!important}'
        '@media (min-width:820px){html body #sky>img,html body #skySpring>img,html body #skySummer>img,html body #skyWinter>img{position:absolute!important;top:0!important;left:50%!important;right:auto!important;width:780px!important;transform:translateX(-50%);-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)}html body #sky,html body[data-court=spring] #skySpring:not([hidden]){left:50%!important;right:auto!important;width:780px!important;transform:translateX(-50%);-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent),linear-gradient(180deg,#000 82%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent),linear-gradient(180deg,#000 82%,transparent);-webkit-mask-composite:source-in;mask-composite:intersect}}'
        '#stOverlay{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;padding:24px;'
        'background:radial-gradient(120% 80% at 50% 0%,#2a2a7a,#090a22 70%);color:#eeeaff;font-family:Nunito,system-ui,sans-serif}'
        '#stOverlay[hidden]{display:none}.stbox{width:min(420px,100%);background:rgba(18,18,42,.92);border:1px solid rgba(200,180,255,.35);'
        'border-radius:24px;padding:26px 22px;box-shadow:0 20px 60px rgba(0,0,0,.5)}.stbox h1{font:700 30px "Cormorant Garamond",serif;margin:0 0 8px}'
        '.stbox p,.stbox li{font-size:16px;line-height:1.5;color:#c9c4ee}.stbox ol{padding-left:20px}'
        '.stbox input{width:100%;box-sizing:border-box;font-size:17px;padding:14px 16px;border-radius:14px;border:1px solid rgba(200,180,255,.4);'
        'background:#0d0d24;color:#fff;margin:10px 0}.stbox button{min-height:48px;padding:0 22px;border-radius:99px;border:0;font:800 16px Nunito,sans-serif;'
        'color:#fff;background:linear-gradient(180deg,#7f9cff,#8a5cf0);box-shadow:0 0 0 2px rgba(255,255,255,.7)}'
        '.stbox .stghost{background:transparent;box-shadow:0 0 0 1px rgba(200,180,255,.5)}.stnote{color:#ffd58a!important;min-height:1.2em}'
        '.stbar{height:10px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden}.stbar i{display:block;height:100%;width:0;'
        'background:linear-gradient(90deg,#7f9cff,#e08cff);transition:width .3s}</style>\n')
h = h.replace('</title>', '</title>\n' + head + '<style id="st-desk-night">' + NIGHT_CSS + '</style>\n', 1)
assert h.count('</head>') == 1
h = h.replace('</head>', '<style id="st-desk-layout">' + LAYOUT_CSS + '</style>\n</head>', 1)
assert h.count('<body>') == 1
h = h.replace('<body>', '<body>\n' + stars_svg(), 1)
i = h.rindex('<script>'); k = h.rindex('</script>')
app = h[i + 8:k]
assert 'const use=n=>window.claude' in app
h = h[:i] + '<script type="text/plain" id="stApp">' + app.replace('</script', '<\\/script') + '</script>\n<script src="/st-shim.js"></script>\n<script src="/st-desk.js"></script>' + h[k + 9:]
out = pathlib.Path('public/index.html'); out.write_text(h)
print('built', out, len(h))
