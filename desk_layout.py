"""Website layout for big screens (Mac): a side menu, a picture banner at the top, and the home page laid out in
two columns with the samples as a grid of cards. Phones never see any of this (everything is inside a
min-width media query, and the side menu is hidden below it). Chosen Dec 31: mockup D."""

W = 1000          # screens at least this wide get the website layout
SIDE = 250        # side menu width
BANNER = 330      # banner height

CSS = f'''
#stSide{{display:none}}
@media (min-width:{W}px){{
 html body{{padding-left:{SIDE}px}}
 #stSide{{display:flex;flex-direction:column;gap:3px;position:fixed;left:0;top:0;bottom:0;width:{SIDE}px;z-index:20;padding:22px 14px;
   background:color-mix(in srgb,var(--bg) 62%,transparent);-webkit-backdrop-filter:blur(14px) saturate(1.1);backdrop-filter:blur(14px) saturate(1.1);border-right:1px solid var(--line);overflow-y:auto}}
 html body[data-court=spring] #stSide{{background:rgba(20,14,9,.6)}}
 #stSide .logo{{display:flex;align-items:center;gap:10px;padding:2px 10px 18px;font-family:'Cormorant Garamond',serif;font-weight:700;font-size:23px;color:var(--ink)}}
 #stSide .logo svg{{width:24px;height:24px;color:var(--co)}}
 #stSide button{{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:11px;width:100%;padding:10px 12px;border-radius:12px;
   font-weight:700;font-size:14.5px;color:var(--ink);opacity:.86;cursor:pointer}}
 #stSide button:hover{{background:color-mix(in srgb,var(--ink) 7%,transparent);opacity:1}}
 #stSide button:focus-visible{{outline:2px solid var(--co);outline-offset:1px}}
 #stSide button.on{{opacity:1;background:color-mix(in srgb,var(--co) 18%,transparent);box-shadow:inset 3px 0 0 var(--co)}}
 #stSide button[disabled]{{cursor:default;opacity:.55}}#stSide button[disabled]:hover{{background:none}}
 #stSide svg{{width:18px;height:18px;flex:none}}
 #stSide .h{{font-size:11px;font-weight:800;letter-spacing:1px;color:var(--mut);padding:16px 12px 6px}}
 #stSide .soon{{margin-left:auto;font-size:10px;font-weight:800;letter-spacing:.5px;padding:2px 7px;border-radius:99px;background:color-mix(in srgb,var(--co) 16%,transparent);color:var(--co)}}
 #stSide .grow{{flex:1}}
 /* the menu button and the phone "back" buttons aren't needed with a side menu */
 .menubtn,#menuBtn{{display:none!important}}
 .nvtop .back{{display:none}}

 /* the court picture keeps its full-width look and its ombre fade; it also flows softly behind the side menu */
 /* home page: two columns under the banner, everything else full width */
 #home.wrap{{max-width:1240px;padding:0 36px 60px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto auto 1fr;column-gap:18px;align-items:start}}
 #home>header{{display:contents}}
 #home .top{{grid-column:1;grid-row:1;min-height:{BANNER - 30}px;display:flex;align-items:flex-end;padding-bottom:84px;margin:0}}
 #home .top h1{{font-size:50px!important}}
 #home .top .tagline{{font-size:16px}}
 #home #streak{{grid-column:2;grid-row:1;align-self:end;justify-self:end;width:min(100%,440px);margin:0 0 50px}}
 #home .sect{{margin:18px 0 12px!important}}
 #home .sect.vsect{{grid-column:1;grid-row:2}}
 #home>h2.sect:not(.vsect){{grid-column:2;grid-row:2}}
 #home .today{{grid-column:1;grid-row:3;margin-top:0;align-self:stretch}}
 #home #cap{{grid-column:2;grid-row:3;margin-top:0;align-self:stretch}}
 #home #vidBtn{{grid-column:1;grid-row:4}}
 #home #reqBtn{{grid-column:2;grid-row:4}}
 #home #vidBtn,#home #reqBtn,#home #nextBtn,#home #errBtn{{margin-top:10px!important;margin-bottom:0!important}}
 #home #nextBtn{{grid-column:1;grid-row:5}}
 #home #errBtn{{grid-column:2;grid-row:5}}
 #home #imp,#home #tabsAt,#home #tabs,#home .sbar,#home #sp-home,#home #sc-home,#home #list,#home .trashrow{{grid-column:1/-1}}
 #home #tabs{{margin-top:22px}}
 /* the two buttons sit in the banner, under the greeting */
 .fabs{{position:absolute!important;left:{SIDE + 36}px!important;top:{BANNER - 86}px!important;bottom:auto!important;transform:none!important;width:auto!important;z-index:6}}
 .fabs>button{{padding-left:22px;padding-right:22px}}

 /* samples as a grid of cards */
 #list,#list .grp,#reqList,#trashList{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:14px;align-items:start}}
 #list .grp{{grid-column:1/-1}}
 #list .grpH,#list>.empty,#list .empty,#reqList>.empty,#trashList>.empty,#list nav,#reqList nav,#trashList nav{{grid-column:1/-1}}
 #list .card,#reqList .card,#trashList .card{{margin:0!important;height:100%}}
 #list .card .th,#reqList .card .th,#trashList .card .th{{width:84px!important;height:84px!important}}
 #list .card h3,#reqList .card h3,#trashList .card h3{{font-size:15px!important;line-height:1.3;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}}

 /* the other pages get more room too */
 #nextView.wrap,#reqView.wrap,#errView.wrap,#vidView.wrap,#trashView.wrap,#setView.wrap,#priView.wrap,#scrView.wrap,#aiView.wrap{{max-width:1100px;padding:{BANNER - 120}px 36px 60px}}
 .nv h1{{font-size:44px;text-shadow:0 2px 12px rgba(0,0,0,.45)}}
 #setView.wrap{{max-width:820px}}
 /* Scripts: a centred list of samples, then a page of its own for writing */
 #scrView.wrap{{max-width:980px}}
 #scrView #scrL .nvtop,#aiView #aiL .nvtop{{display:none}}
 #aiView.wrap{{max-width:860px}}
 #aiView.writing.wrap{{padding-top:60px}}
 #aiW .swtop{{background:none;position:static}}
 #aiW .shead b,#aiW .shead .sm,#aiL>p.sm{{text-shadow:0 1px 10px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.6)}}
 #scrView #scrList{{grid-template-columns:repeat(2,minmax(0,1fr))}}
 #scrView.writing.wrap{{padding-top:60px}}
 #scrW .swtop{{background:none;position:static}}
 #scrW .shead b,#scrW .shead .sm,#scrL>p.sm{{text-shadow:0 1px 10px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.6)}}


 /* pop-up sheets open in the middle of the page instead of sliding up from the bottom */
 #ov{{padding-left:{SIDE}px}}
 #ov .sheet{{border-radius:24px!important;margin:auto}}
}}
'''
