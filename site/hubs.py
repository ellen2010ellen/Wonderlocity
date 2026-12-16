# Hub pages: cruise lines and destinations (exec'd from build.py after _ARTS is built)
_HUB_CSS = """<style>
.hubhero{position:relative;min-height:320px;height:42vh;overflow:hidden;color:#fff;background-size:cover;background-position:center}
.hubhero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,30,28,.25),rgba(20,30,28,.62))}
.hubhero .inner{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:34px}
.hubhero h1{font-size:clamp(32px,5vw,56px);color:#fff;text-shadow:0 2px 16px rgba(0,0,0,.3)}
.hubhero .crumb,.hubhero .crumb a{color:#fff}
.hubnav{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 26px}
.hubnav a{border:1px solid var(--line);background:var(--surface);padding:8px 16px;border-radius:30px;font-size:14.5px}
.hubnav a:hover,.hubnav a.on{background:var(--green);border-color:var(--green);color:#fff}
.hubgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:30px 24px}
@media(max-width:900px){.hubgrid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:600px){.hubgrid{grid-template-columns:1fr}}
.hubgrid .sc{opacity:1;transform:none}
</style>"""

def _pick(pred):
    return [a for k,a in _ARTS.items() if pred(k)]

_ROY = ("icon-of-the-seas","star-of-the-seas","utopia-of-the-seas","cococay","royal-caribbean")
def _is_msc(k): return k.startswith("cruises/msc-")
def _is_roy(k): return k.startswith("cruises/") and not k.startswith("cruises/celebrity") and any(x in k for x in _ROY)
def _is_cel(k): return k.startswith("cruises/celebrity-")
def _is_car(k): return k.startswith("cruises/carnival-")
def _is_bah(k): return k in ("guides/best-shore-excursions-in-nassau","guides/celebration-key-carnival-cruise-guide","guides/bimini-bahamas-cruise-port-guide","guides/nassau-cruise-port-walking-plan","guides/best-beaches-in-nassau-for-cruise-passengers","cruises/perfect-day-at-cococay-guide","cruises/utopia-of-the-seas-from-port-canaveral","cruises/utopia-of-the-seas-restaurants-and-bars","cruises/star-of-the-seas-from-port-canaveral","cruises/msc-seashore-from-port-canaveral","cruises/msc-seashore-restaurants-bars-nightlife","cruises/royal-caribbean-thrill-island-surfside-guide")
def _is_alaska(k): return "alaska" in k
_MEX = ("guides/where-to-go-in-mexico-first-time","guides/cancun-vs-playa-del-carmen-vs-tulum","guides/best-time-to-visit-cancun-riviera-maya","guides/best-beaches-in-mexico","guides/cancun-travel-cost","guides/things-to-know-before-going-to-cancun","guides/3-days-in-cancun-itinerary","essentials/cancun-all-inclusive-packing-list")
def _is_mex(k): return k in _MEX
def _is_carib(k): return k.startswith("cruises/") and not _is_alaska(k) and not k.endswith("disney-cruise-from-port-canaveral") and k not in ("cruises/port-canaveral-vs-miami",) or k=="cruises/port-canaveral-vs-miami"

_CRUISE_NAV = [("All cruises","/cruises/"),("MSC","/cruises/msc/"),("Royal Caribbean","/cruises/royal-caribbean/"),("Carnival","/cruises/carnival/"),("Celebrity","/cruises/celebrity/")]
_DEST_NAV = [("All destinations","/destinations/"),("Caribbean","/destinations/caribbean/"),("Bahamas","/destinations/bahamas/"),("Alaska","/destinations/alaska/"),("Mexico","/destinations/mexico/"),("Maldives","/destinations/maldives/"),("Orlando","/destinations/orlando/"),("Punta Cana","/destinations/punta-cana/")]

def _hub(path, crumb_items, h1, hero, title, desc, intro, arts, nav, here):
    hero_img = hero if hero.startswith("/") else img_url(hero,1920,900)
    body = ('<section class="hubhero" style="background-image:url(\''+hero_img+'\')"><div class="wrap inner"><div class="crumb">'+crumbs(crumb_items)+'</div><h1>'+h1+'</h1></div></section>'
        '<section class="section"><div class="wrap">'+_HUB_CSS+STORY_CSS)
    body += '<div class="hubnav">'+''.join('<a href="'+u+'"'+(' class="on"' if u==here else '')+'>'+n+'</a>' for n,u in nav)+'</div>'
    body += '<p class="sub" style="max-width:62ch;color:var(--muted);margin-bottom:28px">'+intro+'</p>'
    body += '<div class="hubgrid">'+''.join(_story_card(a) for a in arts)+'</div>'
    body += ('<p style="margin-top:36px">Want help choosing? <a href="/contact/"><b>Send me your dates and budget</b></a> and I will come back with a free draft plan within 1-2 business days.</p>')
    body += '</div></section>'
    schema = {"@context":"https://schema.org","@graph":[breadcrumb_schema(crumb_items)]}
    open_path = os.path.join(ROOT,path); os.makedirs(os.path.dirname(open_path),exist_ok=True)
    page(path, title, desc, "https://wonderlocity.com/"+path.replace("index.html",""), body, schema)

def _heroof(slug, fallback):
    a=_ARTS.get(slug)
    if not a: return fallback
    im=a["img"].replace("-card.jpg","-hero.jpg")
    return im if os.path.exists(os.path.join(ROOT,im.lstrip("/"))) else a["img"]

_cr=[("Home","/"),("Cruises","/cruises/")]
_de=[("Home","/"),("Destinations","/destinations/")]
_hub("cruises/msc/index.html",_cr+[("MSC Cruises",None)],"MSC Cruises",_heroof("cruises/msc-world-america-from-miami","wl-msc"),
 "MSC Cruises: Ships, Itineraries, Costs and Tips | Wonderlocity","Every MSC Cruises guide in one place: World America, Seashore, Seaside, Yacht Club, cabins, dining and kids clubs.",
 "MSC sails from Miami and Port Canaveral with some of the newest ships in Florida. Start with the ship you are considering, then read the cabin, dining and Yacht Club guides.",
 _pick(_is_msc),_CRUISE_NAV,"/cruises/msc/")
_hub("cruises/royal-caribbean/index.html",_cr+[("Royal Caribbean",None)],"Royal Caribbean",_heroof("cruises/icon-of-the-seas-from-miami","wl-rci"),
 "Royal Caribbean Cruises: Icon, Star, Utopia, CocoCay, Alaska | Wonderlocity","Royal Caribbean guides: Icon of the Seas, Star of the Seas, Utopia, Perfect Day at CocoCay, Thrill Island and Alaska 2027.",
 "From Icon and Star of the Seas to short Bahamas getaways on Utopia, CocoCay and Alaska in 2027. Every Royal Caribbean guide in one place.",
 _pick(_is_roy),_CRUISE_NAV,"/cruises/royal-caribbean/")
_hub("cruises/carnival/index.html",_cr+[("Carnival",None)],"Carnival Cruise Line",_heroof("cruises/carnival-celebration-from-miami","wl-carnival"),
 "Carnival Cruises: Ships, Itineraries, Costs, Kids | Wonderlocity","Carnival guides: Celebration, Horizon, Mardi Gras, ship classes, Caribbean itineraries and sailing from Norfolk with kids.",
 "Carnival is the value pick for families, with ships out of Miami, Port Canaveral and Norfolk. Start with the ship, then read the line review and itineraries.",
 _pick(_is_car),_CRUISE_NAV,"/cruises/carnival/")
_hub("destinations/caribbean/index.html",_de+[("Caribbean",None)],"Caribbean","wl-caribbean",
 "Caribbean Cruises and Trips: Guides by Ship and Port | Wonderlocity","Caribbean cruise guides from Miami and Port Canaveral: ships, itineraries, costs and what to do in port.",
 "The Caribbean is the easiest first cruise from Florida. These guides cover the ships, ports and costs so you can pick a line and a departure port.",
 _pick(lambda k:k.startswith("cruises/") and not _is_alaska(k) and "disney" not in k and not _is_cel(k)),_DEST_NAV,"/destinations/caribbean/")
_hub("destinations/bahamas/index.html",_de+[("Bahamas",None)],"Bahamas",_heroof("cruises/perfect-day-at-cococay-guide","wl-bahamas"),
 "Bahamas Cruises: CocoCay, Nassau and Short Getaways | Wonderlocity","Bahamas cruise guides: Perfect Day at CocoCay, 3 and 4 night sailings on Utopia and Star of the Seas, MSC Seashore.",
 "Three and four night Bahamas cruises are the easiest way to try a cruise. Guides to CocoCay, the ships that sail there and what is included.",
 _pick(_is_bah),_DEST_NAV,"/destinations/bahamas/")
_hub("destinations/alaska/index.html",_de+[("Alaska",None)],"Alaska",_heroof("cruises/royal-caribbean-alaska-cruises-2027","wl-alaska"),
 "Alaska Cruises 2027: Ships, Ports, Glaciers | Wonderlocity","Alaska cruise guides for 2027: ships, ports, Hubbard Glacier and what it costs.",
 "Alaska is a different kind of cruise: glaciers, wildlife and small ports. Start with the 2027 Royal Caribbean overview.",
 _pick(_is_alaska),_DEST_NAV,"/destinations/alaska/")
_hub("destinations/mexico/index.html",_de+[("Mexico",None)],"Mexico","mx-playa",
 "Mexico Travel Guides: Cancun, Riviera Maya, Tulum, Los Cabos | Wonderlocity","Mexico travel guides: where to go for the first time, Cancun vs Playa del Carmen vs Tulum, best time to visit and the best beaches.",
 "Mexico has several very different coasts. Start with where to go for the first time, then compare Cancun, Playa del Carmen and Tulum, check the best months and pick a beach.",
 _pick(_is_mex),_DEST_NAV,"/destinations/mexico/")
_hub("cruises/celebrity/index.html",_cr+[("Celebrity",None)],"Celebrity Cruises",_heroof("cruises/celebrity-edge-alaska-2027-from-seattle","wl-celebrity"),
 "Celebrity Cruises: Celebrity Edge, Alaska 2027, Dining | Wonderlocity","Celebrity Cruises guides: Celebrity Edge, how Celebrity compares with Royal Caribbean and Carnival, dining, Alaska 2027 and Australia.",
 "Celebrity is the calmer, more upscale choice. Start with the Celebrity Edge ship guide, then see where she sails in 2027.",
 _pick(_is_cel),_CRUISE_NAV,"/cruises/celebrity/")

# ---- "Choose your line / destination" tiles on the main Cruises and Destinations pages ----
def _tiles(items):
    o='<section class="section" style="padding-bottom:0"><div class="wrap">'+_HUB_CSS+'<style>.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.tile{position:relative;display:block;aspect-ratio:4/3;border-radius:var(--radius);overflow:hidden;color:#fff;background-size:cover;background-position:center}.tile:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,30,28,.05),rgba(20,30,28,.72))}.tile span{position:absolute;left:16px;right:16px;bottom:14px;z-index:2}.tile b{display:block;font-family:Fraunces,serif;font-size:22px;font-weight:500}.tile small{font-size:13.5px;opacity:.9}@media(max-width:900px){.tiles{grid-template-columns:repeat(2,1fr)}}@media(max-width:480px){.tile b{font-size:18px}}</style>'
    o+='<h2 style="margin-bottom:18px">Choose where to start</h2><div class="tiles">'
    for name,url,hero,cnt in items:
        im=hero if hero.startswith("/") else img_url(hero,800,600)
        o+='<a class="tile" href="'+url+'" style="background-image:url(\''+im+'\')"><span><b>'+name+'</b><small>'+str(cnt)+(' article' if cnt==1 else ' articles')+'</small></span></a>'
    return o+'</div></div></section>'
def _inject(path, html):
    p=os.path.join(ROOT,path); t=open(p,encoding='utf-8').read()
    i=t.index('</section>',t.index('class="phero"'))+len('</section>')
    open(p,'w',encoding='utf-8').write(t[:i]+html+t[i:])
_n=lambda f: len(_pick(f))
_inject("cruises/index.html",_tiles([
 ("MSC Cruises","/cruises/msc/",_heroof("cruises/msc-world-america-from-miami","wl-msc"),_n(_is_msc)),
 ("Royal Caribbean","/cruises/royal-caribbean/",_heroof("cruises/icon-of-the-seas-from-miami","wl-rci"),_n(_is_roy)),
 ("Carnival","/cruises/carnival/",_heroof("cruises/carnival-celebration-from-miami","wl-carnival"),_n(_is_car)),
 ("Celebrity","/cruises/celebrity/",_heroof("cruises/celebrity-edge-alaska-2027-from-seattle","wl-celebrity"),_n(_is_cel))]))
_inject("destinations/index.html",_tiles([
 ("Caribbean","/destinations/caribbean/","wl-caribbean",_n(lambda k:k.startswith("cruises/") and not _is_alaska(k) and "disney" not in k and not _is_cel(k))),
 ("Bahamas","/destinations/bahamas/",_heroof("cruises/perfect-day-at-cococay-guide","wl-bahamas"),_n(_is_bah)),
 ("Alaska","/destinations/alaska/",_heroof("cruises/royal-caribbean-alaska-cruises-2027","wl-alaska"),_n(_is_alaska)),
 ("Mexico","/destinations/mexico/","mx-playa",_n(_is_mex))]))
