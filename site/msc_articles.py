# MSC Cruises feature articles. Executed from build.py (shares its globals: page, crumbs, faq_block, advisory, ...).
# Bright "travel brochure" theme. All photos: MSC Cruises (img/msc/).

_MX_CSS = """<style>
.mx{--ink:#0b2540;--bg:#f2faff;--surface:#fff;--green:#0a6fdc;--green-dark:#073b7a;--sand:#e1f3fc;--gold:#ff6b57;--muted:#506f89;--line:#cde5f4;--aqua:#1ec1e6;--sun:#ffc43d;--navy:#06284f;
 background:linear-gradient(180deg,#f2faff 0%,#fff 30%,#e9f6ff 100%);color:var(--ink);overflow:hidden}
.mx .btn-green{background:linear-gradient(135deg,#0a6fdc,#18a9e6)}.mx .btn-green:hover{background:#073b7a}
.mx .btn-gold{background:#ff6b57}.mx .btn-gold:hover{background:#e9503c}
.mx .btn-ghost{border-color:#0a6fdc;color:#073b7a;background:#fff}.mx .btn-ghost:hover{background:#e1f3fc}
.mx .cf-hero.phero{min-height:min(88vh,820px);background-position:center}
.mx .cf-hero.phero:before{background:linear-gradient(180deg,rgba(4,30,72,.78) 0%,rgba(5,70,140,.42) 38%,rgba(0,40,90,0) 62%)}
.mx .cf-hero .kicker{display:inline-block;align-self:flex-start;width:fit-content;background:#1ec1e6;color:#04284f;font-weight:600;border-radius:30px;padding:6px 16px;letter-spacing:.12em;font-size:12.5px}
.mx .cf-hero h1{text-shadow:0 3px 24px rgba(0,30,70,.45);font-weight:500;max-width:17ch}
.mx .mx-wave{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:84px;z-index:3;display:block}
.mx .cf-stats{background:linear-gradient(135deg,#06284f,#0a6fdc 70%,#1ec1e6);box-shadow:0 20px 50px rgba(6,40,79,.28);margin-top:-34px}
.mx .cf-stats div{border-right-color:rgba(255,255,255,.22)}
.mx .cf-stats b{color:#fff}.mx .cf-stats span{color:#bfe8ff}
.mx .cf-intro .lede{color:#073b7a}
.mx .cf-intro .pill{background:#fff;border:1.5px solid #bfe2f5;color:#073b7a;font-weight:500}.mx .cf-intro .pill b{color:#ff6b57}
.mx .cf-rate{border-color:#cde5f4;box-shadow:0 6px 18px rgba(10,111,220,.08)}
.mx .cf-rate .st{color:#ffb400}.mx .cf-rate .st i{color:#cfe3f1}
.mx .cf-text{counter-reset:ch}
.mx .cf-text h2{counter-increment:ch;color:#073b7a}
.mx .cf-text h2::before{content:counter(ch,decimal-leading-zero);display:inline-block;font:600 13px/1 Inter,sans-serif;background:#1ec1e6;color:#04284f;border-radius:30px;padding:6px 11px;margin-right:12px;vertical-align:middle;letter-spacing:.1em;position:relative;top:-3px}
.mx .cf-text h2::after{content:"";display:block;width:84px;height:6px;border-radius:6px;background:linear-gradient(90deg,#1ec1e6,#0a6fdc);margin-top:12px}
.mx .cf-text figure{border:7px solid #fff;border-radius:26px;box-shadow:0 16px 44px rgba(6,40,79,.2);background:#fff}
.mx .cf-text figure img{border-radius:18px}
.mx .cf-text figcaption{background:#fff;color:#506f89;text-align:center;padding:10px 12px 4px}
.mx .cf-duo figure,.mx .mx-trio figure{margin:0}
.mx .mx-duo.tall img{aspect-ratio:3/4;object-fit:cover}
.mx .mx-trio{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:34px -40px}
.mx .mx-trio img{aspect-ratio:3/4;object-fit:cover;height:100%}
.mx .mx-trio figcaption{font-size:13px}
.mx .cf-quote{border-left:0;background:linear-gradient(135deg,#0a6fdc,#1ec1e6);color:#fff;border-radius:22px;padding:26px 30px;font-size:25px;box-shadow:0 12px 30px rgba(10,111,220,.25)}
.mx .mx-tip{background:#fff7e0;border:2px dashed #ffc43d;border-radius:20px;padding:18px 22px;margin:28px 0}
.mx .mx-tip b{display:block;font-family:Fraunces,serif;font-weight:500;font-size:21px;color:#7a4a00;margin-bottom:4px}
.mx .mx-tip p{margin:0;font-size:17px;line-height:1.55}
.mx .cf-text .facts3 div{background:#fff;border:1.5px solid #cde5f4;box-shadow:0 6px 16px rgba(10,111,220,.07)}
.mx .cf-text .facts3 b{color:#0a6fdc}
.mx .cf-box.yes{background:#dcf4fb}.mx .cf-box.yes h3{color:#073b7a}
.mx .cf-box.no{background:#ffebe6}.mx .cf-box.no h3{color:#d0432f}
.mx .cf-zones th{color:#506f89;border-bottom-color:#a9d3ec}.mx .cf-zones td{border-bottom-color:#d7ebf7}.mx .cf-zones td:first-child{color:#073b7a}
.mx .cf-chips span{background:#fff;border:1.5px solid #bfe2f5;color:#073b7a}
.mx .cf-card{border:0;box-shadow:0 18px 44px rgba(6,40,79,.16);border-top:7px solid #1ec1e6}
.mx .cf-card .price{color:#073b7a}.mx .cf-card .from{color:#ff6b57}
.mx .cf-card.alt{background:linear-gradient(135deg,#dff4fc,#c8ebfa);border-top:0;box-shadow:none}
.mx .cf-itin{background:linear-gradient(180deg,#073b7a 0%,#0a6fdc 62%,#18b3e8 100%);position:relative;margin-top:92px;padding-top:56px}
.mx .cf-itin::before{content:"";position:absolute;left:0;right:0;top:-47px;height:48px;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 48' preserveAspectRatio='none'><path d='M0 48V26C200 0 400 48 620 26S1040 0 1240 26 1380 40 1440 22V48Z' fill='%23073b7a'/></svg>") bottom/100% 100% no-repeat}
.mx .cf-itin h2{color:#fff}.mx .cf-itin .sub{color:#cfeeff}
.mx .cf-trip{box-shadow:0 14px 34px rgba(0,20,60,.3)}
.mx .cf-trip .tag{background:#ff6b57}
.mx .cf-trip .nights{color:#073b7a}
.mx .cf-trip .chips span{background:#e9f6fd;border-color:#bfe2f5}
.mx .cf-gal h2,.mx .cf-score h2,.mx .cf-after h2{color:#073b7a}
.mx .cf-mosaic figure{border-radius:20px;box-shadow:0 8px 22px rgba(6,40,79,.16)}
.mx .ctaband{background:linear-gradient(135deg,#073b7a,#0a6fdc 70%,#18b3e8)}
.mx .faq details{border-color:#cde5f4}.mx .faq summary::before{color:#ff6b57}
.mx .related a{background:#fff;border:1.5px solid #bfe2f5;color:#073b7a}
@media(max-width:980px){.mx .mx-trio{margin-left:0;margin-right:0}}
@media(max-width:640px){.mx .cf-hero.phero{min-height:560px;background-size:cover;background-repeat:no-repeat;background-position:var(--hero-m,50% 70%)}.mx .mx-wave{height:48px}.mx .mx-trio{grid-template-columns:1fr 1fr}.mx .mx-trio figure:last-child{grid-column:span 2}.mx .mx-trio figure:last-child img{aspect-ratio:16/10}.mx .cf-quote{font-size:21px;padding:20px 22px}.mx .cf-itin{margin-top:70px}.mx .cf-text h2::before{display:block;width:max-content;margin:0 0 8px;top:0}}
</style>"""

def _mi(name, alt, w=1400, h=933):
    return '<img src="/img/msc/'+name+'.jpg" alt="'+alt+'" loading="lazy" width="'+str(w)+'" height="'+str(h)+'">'

def mf(name, alt, cap, w=1400, h=933):
    return '<figure>'+_mi(name,alt,w,h)+'<figcaption>'+cap+' Photo: MSC Cruises.</figcaption></figure>'

def mduo(a, b, tall=False):
    out = '<div class="cf-duo mx-duo'+(' tall' if tall else '')+'">'
    for name, alt, cap in (a, b):
        out += '<figure>'+_mi(name,alt,1300,865)+'<figcaption>'+cap+' Photo: MSC Cruises.</figcaption></figure>'
    return out+'</div>'

def mtrio(a, b, c):
    out = '<div class="mx-trio">'
    for name, alt, cap in (a, b, c):
        out += '<figure>'+_mi(name,alt,1000,1000)+'<figcaption>'+cap+'</figcaption></figure>'
    return out+'</div>'

def mtip(t, x):
    return '<div class="mx-tip"><b>'+t+'</b><p>'+x+'</p></div>'

def mfacts(items):
    return '<div class="facts3">'+"".join('<div><b>'+a+'</b>'+b+'</div>' for a,b in items)+'</div>'

_MX_WAVE = '<svg class="mx-wave" viewBox="0 0 1440 84" preserveAspectRatio="none" aria-hidden="true"><path d="M0 50C180 10 360 84 600 52S1000 4 1200 46 1380 70 1440 40V84H0Z" fill="#f2faff"/></svg>'
_MX_NOTE = '<p><em>Details last checked in December 2026. MSC changes schedules, venues and prices, so confirm everything before you book.</em></p>'

def mx_page(c):
    slug = c["slug"]; url = "https://wonderlocity.com/"+slug+"/"
    crumbs_l = [("Home","/"),("Cruises","/cruises/"),(c["crumb"],None)]
    h = '<div class="mx"><section class="cf-hero phero" style="background-image:url(\'/img/msc/'+c["hero"]+'.jpg\');background-position:'+c["hero_pos"]+';--hero-m:'+c["hero_pos_m"]+'"><div class="wrap inner">'
    h += '<div class="crumb">'+crumbs(crumbs_l)+'</div><p class="kicker">'+c["kicker"]+'</p><h1>'+c["h1"]+'</h1></div>'+_MX_WAVE+'</section>'
    h += '<div class="cf-stats">'+"".join('<div><b>'+a+'</b><span>'+b+'</span></div>' for a,b in c["stats"])+'</div>'
    h += '<div class="cf-intro"><p class="lede">'+c["lede"]+'</p><div class="pillrow">'+"".join('<span class="pill">'+p+'</span>' for p in c["pills"])+'</div>'
    h += '<div class="heroactions"><a class="btn btn-green" href="/contact/">Get this cruise priced</a>'+('<a class="btn-ghost" href="#itineraries">'+c["jump"]+'</a>' if c.get("cards") else '')+'</div></div>'
    if c.get("scores"):
        h += '<section class="cf-score"><h2>'+c["short"]+' at a glance</h2><p class="sub">Our advisor score, based on the ship\'s published features. It is not a guest review.</p><div class="cf-rates">'
        for t,n,d in c["scores"]:
            h += '<div class="cf-rate"><p class="t">'+t+'</p>'+_stars(n)+'<p class="n">'+str(n)+' / 5</p><p>'+d+'</p></div>'
        h += '</div></section>'
    h += '<div class="cf-main"><article class="cf-text">'+c["body_html"]+'</article>'
    h += '<aside class="cf-side"><div class="cf-card"><p class="from">'+c.get("price_label","Fares from")+'</p><p class="price">'+c["price"]+' <small>per person</small></p><p class="note">'+c["price_note"]+'</p><ul>'
    h += "".join('<li><span>'+a+'</span>'+b+'</li>' for a,b in c["side"])
    h += '</ul><a class="btn btn-green" href="/contact/">Get this cruise priced</a></div>'
    h += '<div class="cf-card alt"><h3>'+c["alt_h"]+'</h3><p>'+c["alt_p"]+'</p><a class="btn btn-gold" href="/contact/">Start a free planning chat</a></div></aside></div>'
    cards = c.get("cards")
    if cards:
        h += '<section class="cf-itin" id="itineraries"><div class="wrap"><h2>'+c["itin_h"]+'</h2><p class="sub">'+c["itin_sub"]+'</p><div class="cf-cards c'+str(len(cards))+'">'
        for n,u,ph,tag,ports,desc,when in cards:
            h += '<div class="cf-trip"><div class="ph" style="background-image:url(\'/img/msc/'+ph+'.jpg\')"></div><div class="b"><span class="tag">'+tag+'</span><div class="nights">'+n+' <small>'+u+'</small></div><div class="chips">'+"".join("<span>"+p+"</span>" for p in ports)+'</div><p>'+desc+'</p><p class="when">'+when+'</p><a class="btn btn-green" href="/contact/">Get this priced</a></div></div>'
        h += '</div></div></section>'
    h += '<section class="cf-gal"><div class="wrap"><h2>'+c.get("gal_h","Photo tour")+'</h2><div class="cf-mosaic ten">'
    for nm,cls,alt in c["mosaic"]:
        h += '<figure class="'+cls+'">'+_mi(nm,alt,1200,800)+'</figure>'
    h += '</div><p class="cf-credit">'+c["credit"]+'</p></div></section>'
    fhtml, fsch = faq_block(c["faqs"])
    h += '<section class="cf-after">'+fhtml+advisory+'<p class="eyebrow">Keep exploring</p><div class="related">'
    for rn,ru in c["related"]:
        h += '<a href="'+ru+'">'+rn+'</a>'
    h += '</div></section></div>'
    graph=[breadcrumb_schema(crumbs_l),article_node(c["h1"],c["desc"],url),fsch]
    page(slug+"/index.html", c["title"], c["desc"], url, _CF_CSS+_CF_EXTRA_CSS+_MX_CSS+h, {"@context":"https://schema.org","@graph":graph})

_MXC = "All photos: MSC Cruises."
_MX_SERIES = [("MSC World America from Miami","/cruises/msc-world-america-from-miami/"),("MSC World America cabins and suites","/cruises/msc-world-america-cabins-and-suites/"),("MSC World America dining and kids","/cruises/msc-world-america-dining-and-kids/"),("MSC Seashore from Port Canaveral","/cruises/msc-seashore-from-port-canaveral/"),("MSC Seashore restaurants and bars","/cruises/msc-seashore-restaurants-bars-nightlife/"),("MSC Seaside from Miami","/cruises/msc-seaside-from-miami/"),("MSC Yacht Club guide","/cruises/msc-yacht-club-guide/")]
def _rel(slug, extra):
    me = "/"+slug+"/"
    return [x for x in _MX_SERIES if x[1] != me][:4] + extra
_MX_EXTRA = [("Cruises from Miami","/cruises/cruises-from-miami/"),("Port Canaveral vs Miami","/cruises/port-canaveral-vs-miami/"),("Family cruise packing list","/essentials/family-cruise-packing-list/")]

# =====================================================================
# 1. MSC World America from Miami
# =====================================================================
_wa_body = (
 '<h2>MSC World America: the short version</h2>'
 '<p class="big">MSC World America is one of the biggest ships in the MSC fleet, and it sails seven-night Caribbean cruises from Miami all year.</p>'
 '<p>The ship entered service in 2025 as the second ship of MSC\'s World class, and it is powered by LNG. It sails from the new MSC Miami Cruise Terminal at PortMiami. Departures are on Saturdays, and the route alternates between an Eastern and a Western Caribbean itinerary, with a call at MSC\'s private island Ocean Cay on both.</p>'
 + mf("wa-hero","MSC World America sailing on a calm blue sea","MSC World America at sea.",2000,1442)
 + mfacts([("215,863","gross tons"),("1,093 ft","long, 154 ft wide"),("22 decks","17 open to guests")])
 + '<h2>Two ways to cruise: Eastern or Western Caribbean</h2>'
 '<p>The Eastern route visits San Juan in Puerto Rico, Puerto Plata in the Dominican Republic, and Ocean Cay. The Western route visits Costa Maya and Cozumel in Mexico, Roatan in Honduras, and Ocean Cay. Because the ship alternates week by week, you can pick the ports you like and then choose the Saturday that matches. Longer 14-night sailings combine both routes.</p>'
 + mf("wa-ocean-cay","Aerial view of MSC World America docked at Ocean Cay in the Bahamas","MSC World America at Ocean Cay MSC Marine Reserve.",2000,1700)
 + '<h2>The World Galleria and the World Promenade</h2>'
 '<p>The ship is built around two big social spaces. The <strong>World Galleria</strong> is a three-deck indoor promenade packed with restaurants, bars, shops and entertainment. The <strong>World Promenade</strong> is the open-air extension at the back of the ship, with more places to eat, a coffee bar and shops, plus a light show in the evening.</p>'
 + mduo(("wa-paxos","Paxos On The Go counter on the World Promenade of MSC World America","Paxos On The Go, one of the casual stops on board."),("wa-harbour-bar","The Harbour Bar and Bites with colorful tiles on MSC World America","The Harbour Bar &amp; Bites."))
 + '<h2>Water slides, a ropes course and a 10-deck drop</h2>'
 '<p>The top deck is the family playground. The <strong>Harbour Aquapark</strong> on Deck 20 has four big water slides and splash pools for little kids, and it is free. The Adventure Trail ropes course is free too, and so is <strong>Jaw Drop @ The Spiral</strong>, a dry slide that drops ten decks. A few things cost extra: the Cliffhanger swing ride is about $10 a ride, bumper cars at the MSC Sportplex about $7, and the Formula 1 simulator about $12 per person.</p>'
 + mtip("Check before you go","Ride prices and rules come from a recent ship review and can change. Ask me to confirm what is free on your sailing date.")
 + '<h2>Pools for every mood</h2>'
 '<table class="cf-zones"><tr><th>Pool</th><th>Who it is for</th><th>Good to know</th></tr>'
 '<tr><td>Mar Azul</td><td>Everyone</td><td>The main pool on the top deck, with La Perla Bar nearby.</td></tr>'
 '<tr><td>Botanic Garden Pool</td><td>Everyone</td><td>Indoor, with a retractable glass roof, two levels and hot tubs.</td></tr>'
 '<tr><td>Zen Pool</td><td>Adults only</td><td>Two pools and hot tubs, with its own Zen Bar.</td></tr>'
 '<tr><td>Yacht Club sundeck pool</td><td>Yacht Club guests</td><td>Private pool and whirlpool, see our <a href="/cruises/msc-yacht-club-guide/">Yacht Club guide</a>.</td></tr></table>'
 '<h2>Dining: what is included and what costs extra</h2>'
 '<p>The main dining rooms, the buffets and the casual pool-deck spots are included in the fare. The specialty restaurants cost extra: Hola! Tacos &amp; Cantina, Eataly, Butcher\'s Cut steakhouse, Paxos (Greek seafood) and Kaito Teppanyaki and Sushi. See the full list with prices in our <a href="/cruises/msc-world-america-dining-and-kids/">dining and kids guide</a>.</p>'
 + mf("wa-esagono","The Esagono Hexagon main dining room on MSC World America","The Esagono/Hexagon main restaurant.")
 + '<h2>Cabins: from inside to a two-story suite</h2>'
 '<p>MSC World America has 31 cabin categories, from windowless inside cabins to balcony cabins and the Yacht Club suites. Some balcony cabins face the World Promenade instead of the sea, which is fun for people-watching but not for sunsets. Our <a href="/cruises/msc-world-america-cabins-and-suites/">cabins and suites guide</a> shows every type with photos.</p>'
 + mf("wa-junior-aurea","A Junior Suite Aurea with a window onto the Promenade and ocean view on MSC World America","A Junior Suite Aurea with Promenade and ocean view.")
 + '<h2>Ocean Cay: MSC\'s private island</h2>'
 '<p>Both routes include a day at <strong>Ocean Cay MSC Marine Reserve</strong>, a 95-acre island in the Bahamas about 65 miles east of Miami. Ships dock at a pier, so there is no tendering. The island has eight beaches (one is for crew), a free tram, a lighthouse you can climb, and a daily free buffet. Reef-safe sunscreen is requested, and you need a keycard rather than a passport on shore. Cabanas for up to six start around $249. The details come from a 2024 visitor report, so confirm them before you go.</p>'
 '<h2>How much does an MSC World America cruise cost?</h2>'
 '<p>CruiseMapper lists seven-night sailings from Miami starting at about <strong>$453</strong> per person for a December 2026 departure, and up to about $732 for a February 2027 week. Fourteen-night sailings start around $1,005 and go higher over the holidays. These are "from" fares for two people sharing a cabin, and they do not include the extras below.</p>'
 '<table class="cf-zones"><tr><th>Extra</th><th>About</th><th>Note</th></tr>'
 '<tr><td>Service charge</td><td>$16 to $20 a day</td><td>Per adult. Half price for ages 2 to 11, free under 2.</td></tr>'
 '<tr><td>Wi-Fi</td><td>$16 to $20 a day</td><td>Per device. Some suites get it included.</td></tr>'
 '<tr><td>Bar bills</td><td>15% added</td><td>Gratuity on drinks.</td></tr>'
 '<tr><td>Specialty dinner</td><td>About $40 to $55</td><td>Per person, depending on the restaurant.</td></tr></table>'
 '<h2>Who should book MSC World America</h2>'
 '<p>Pick it if you want a big, modern ship with lots to do, a water park that is free, and a Miami departure with an Ocean Cay beach day. It suits families with school-age kids, groups of friends, and couples who like variety. Skip it if you want a small, quiet ship or you dislike crowds. Not sure? Tell me your dates and who is traveling, and I will compare it with other Miami sailings.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-world-america-from-miami", crumb="MSC World America from Miami",
 title="MSC World America Cruise From Miami: Itinerary, Cost, Tips | Wonderlocity",
 desc="MSC World America cruise from Miami: 7-night Eastern and Western Caribbean routes, Ocean Cay, fares from about $453, pools, water park and tips.",
 hero="wa-hero", hero_pos="50% 60%", hero_pos_m="50% 60%",
 kicker="MSC Cruises &middot; Miami, Florida", h1="MSC World America from Miami",
 short="MSC World America",
 stats=[("215,863","gross tons"),("1,093 ft","long"),("22","decks"),("5,240+","guests")],
 lede="A giant, modern ship with a free water park, a 10-deck dry slide and a private-island beach day. Here is what a week on MSC World America really looks like, and what it costs.",
 pills=['Fares <b>from about $453</b> per person','<b>7 nights</b> every Saturday','Eastern &amp; Western Caribbean'],
 scores=[("Family fun",5,"Free water park, ropes course, 10-deck dry slide"),("Kids clubs",4,"Doremiland playrooms by age, plus a Lego room"),("Dining variety",4,"Many included venues, plus six specialty options"),("Nightlife &amp; shows",4,"Big theater shows, lounge acts, disco arena"),("Pools &amp; beach vibe",5,"Four pool areas plus Ocean Cay beaches"),("Quiet time",3,"Adults-only Zen Pool and Yacht Club retreats")],
 body_html=_wa_body,
 price="$453", price_note="Double occupancy. Seven-night fares listed from about $453 to $732, 14-night from about $1,005.",
 side=[("Ship","MSC World America"),("Homeport","Miami (PortMiami)"),("Length","7 nights"),("Goes to","Eastern or Western Caribbean"),("Private island","Ocean Cay")],
 alt_h="Planning around Miami?", alt_p="I can plan flights, a pre-cruise hotel and the cruise together.",
 jump="See itineraries", itin_h="MSC World America itineraries from Miami", itin_sub="Two seven-night routes that alternate every Saturday, plus a double-length option. Ask for the price on your dates.",
 cards=[("7","nights","wa-ocean-cay","Eastern Caribbean",["San Juan","Puerto Plata","Ocean Cay"],"Puerto Rico, the Dominican Republic and a beach day at MSC's private island.","Saturday departures, alternating with the Western route"),
        ("7","nights","wa-hero","Western Caribbean",["Costa Maya","Roatan","Cozumel","Ocean Cay"],"Mexico and Honduras, with a beach day at Ocean Cay.","Saturday departures, alternating with the Eastern route"),
        ("14","nights","wa-paxos","Both routes in one",["Roatan","Costa Maya","Cozumel","Puerto Plata","San Juan","Ocean Cay"],"Two weeks that combine the Western and Eastern itineraries, with Ocean Cay twice.","Check live dates, example sailing November 21, 2026")],
 mosaic=[("wa-harbour-bar","w2","The Harbour Bar and Bites on MSC World America"),("wa-bubbles","h2","The Bubbles restaurant on MSC World America"),("wa-mini-club","","The kids mini club on MSC World America"),("wa-studio","w2","A Studio Ocean View cabin on MSC World America"),("wa-esagono","","The Esagono Hexagon restaurant"),
         ("wa-paxos","w2","Paxos On The Go on MSC World America"),("wa-yc-owner-terrace","h2","Terrace with whirlpool of a Yacht Club Owner's Suite"),("wa-yc-deluxe","","A Yacht Club Deluxe Suite"),("wa-ocean-cay","w2","MSC World America at Ocean Cay"),("wa-junior-aurea","","A Junior Suite Aurea")],
 credit=_MXC,
 faqs=[("Where does MSC World America sail from?","MSC World America is based at PortMiami in Miami, Florida, and sails from the MSC Miami Cruise Terminal. Its regular itineraries are seven-night Eastern and Western Caribbean cruises."),
  ("How much does an MSC World America cruise cost?","CruiseMapper lists seven-night sailings from Miami starting at about $453 per person for two sharing a cabin, up to about $732 for a February 2027 departure. Fourteen-night sailings start around $1,005. Taxes, service charges and extras are additional, so ask for a live quote on your dates."),
  ("Which islands does MSC World America visit?","The Eastern route calls at San Juan, Puerto Plata and Ocean Cay. The Western route calls at Costa Maya, Cozumel, Roatan and Ocean Cay. Ocean Cay is MSC's private island in the Bahamas."),
  ("Is MSC World America good for kids?","Yes for most families. The Harbour Aquapark water slides and the ropes course are free, and Doremiland has indoor play areas split by age group. Check height and age rules for each activity."),
  ("What is included in an MSC World America fare?","The main dining rooms, the buffets, casual spots such as La Boca Grill, the shows, the pools, the water slides and the ropes course are included. Specialty restaurants, most drinks, Wi-Fi, the thermal spa area and some attractions cost extra."),
  ("Do I need a passport for a cruise from Miami?","On a closed-loop cruise that starts and ends in the US, American citizens can often board with proof of citizenship and a government ID, but a passport is strongly recommended. Rules depend on your citizenship, so check before you book.")],
 related=_rel("cruises/msc-world-america-from-miami", _MX_EXTRA)))

# =====================================================================
# 2. MSC World America cabins and suites
# =====================================================================
_wac_body = (
 '<h2>MSC World America cabins: the short version</h2>'
 '<p class="big">MSC World America has 31 cabin categories, so the right cabin depends on how much you want to spend and how much time you will spend inside it.</p>'
 '<p>There are three windowless inside categories, five ocean-view categories with a window, ten balcony categories, and then the suites. Six of the balcony categories face the sea, and four face the indoor World Promenade. Above that sit the Yacht Club suites, which are a private area inside the ship.</p>'
 + mf("wa-studio","A Studio Ocean View cabin with a round porthole on MSC World America","A Studio Ocean View cabin (category OS).")
 + '<h2>Ocean-view and balcony: the middle of the ship</h2>'
 '<p>An ocean-view cabin has a window but no balcony. A balcony cabin adds a private outdoor space, and the outward-facing categories all have similar size, so the price difference comes down to deck and location. If you pick a cabin facing the World Promenade, you will look onto a lively indoor street with shops and bars instead of the ocean.</p>'
 + mf("wa-junior-aurea","A Junior Suite Aurea with sofa area and a window facing the Promenade on MSC World America","A Junior Suite Aurea with Promenade and ocean view (category SRP).")
 + mtip("Tip for light sleepers","A cabin facing the World Promenade is fun, but it is near the evening light show and the crowds. If quiet matters, ask me for an outward-facing cabin away from public areas.")
 + '<h2>Yacht Club suites: size and style</h2>'
 '<p>The Yacht Club is a ship-within-a-ship with its own lounge, restaurant, sundeck and butler service. Suites start with the Deluxe at about 323 square feet including the balcony, and go up to the two-story Duplex suites and the huge Royal and Owner\'s suites.</p>'
 + mduo(("wa-yc-deluxe","A Yacht Club Deluxe Suite with a balcony and ocean view on MSC World America","A Yacht Club Deluxe Suite (category YC1)."),("wa-yc-owner","A Yacht Club Owner's Suite bedroom on MSC World America","A Yacht Club Owner's Suite with whirlpool bath (category YC4)."))
 + '<table class="cf-zones"><tr><th>Suite</th><th>Size</th><th>What to know</th></tr>'
 '<tr><td>Deluxe</td><td>About 323 sq ft</td><td>The smallest Yacht Club suite, with a balcony.</td></tr>'
 '<tr><td>Duplex</td><td>560 to 829 sq ft</td><td>Two floors, nine on the ship.</td></tr>'
 '<tr><td>Royal</td><td>About 1,000 sq ft</td><td>Four on the ship.</td></tr>'
 '<tr><td>Owner\'s</td><td>About 1,539 and 1,636 sq ft</td><td>The biggest suites, some with a whirlpool on the terrace.</td></tr>'
 '<tr><td>Grand suites</td><td>Up to 872 sq ft</td><td>Outside the Yacht Club, with fewer perks.</td></tr></table>'
 + mf("wa-yc-owner-terrace","A private terrace with a whirlpool and table outside a Yacht Club Owner's Suite","The terrace and whirlpool of an Owner's Suite.")
 + '<h2>Sister-ship preview: Aurea suites on MSC World Atlantic</h2>'
 '<p>MSC World America\'s sister ship, MSC World Atlantic, has similar suite styles. These photos of a Grand Suite Aurea with terrace and a Yacht Club Duplex Suite show what the top categories look like in this ship class.</p>'
 + mduo(("wa2-grand-aurea","A balcony of a Grand Suite Aurea with Terrace on MSC World Atlantic","A Grand Suite Aurea with terrace on MSC World Atlantic."),("wa2-yc-duplex","A Yacht Club Duplex Suite with a whirlpool bath on MSC World Atlantic","A Yacht Club Duplex Suite on MSC World Atlantic."))
 + '<h2>How much do the cabins cost?</h2>'
 '<p>Seven-night sailings from Miami start at about <strong>$453</strong> per person for the cheapest cabin. As a sample from a recent review of an October sailing, interior cabins were about $645, ocean-view and balcony cabins about $935, suites about $1,845, and Yacht Club about $3,435 per person. Prices move with the season, so use these as a comparison, not a quote.</p>'
 '<p>There is also a higher-priced fare tier that includes a drink package and Wi-Fi, which can save money if you plan to use both. Remember the daily service charge, about $16 to $20 per adult.</p>'
 '<div class="cf-two"><div class="cf-box yes"><h3>Cabin basics</h3><ul><li>In-room safe, hair dryer, 110V and 220V outlets</li><li>31 categories on the ship</li><li>Some balconies face the Promenade</li></ul></div><div class="cf-box no"><h3>Not on board</h3><ul><li>No self-service laundry</li><li>Cabin movies cost about $12 each</li><li>Laundry and pressing cost extra</li></ul></div></div>'
 '<h2>How to pick: a quick guide</h2>'
 '<p><strong>On a budget?</strong> Choose an ocean-view cabin to get daylight, and spend your time on deck. <strong>Family of four?</strong> Look at balcony cabins that sleep four, and ask me which categories fit. <strong>Special occasion?</strong> A Junior Suite Aurea or a Yacht Club Deluxe gives you a real step up without the top prices. <strong>Want a lot of space?</strong> Look at the Duplex and Royal suites.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-world-america-cabins-and-suites", crumb="MSC World America cabins and suites",
 title="MSC World America Cabins and Suites: Types, Sizes, Prices | Wonderlocity",
 desc="MSC World America cabins explained: inside, ocean view, balcony, Aurea and Yacht Club suites with sizes, photos and sample prices from Miami.",
 hero="wa-yc-owner-terrace", hero_pos="50% 55%", hero_pos_m="50% 55%",
 kicker="MSC Cruises &middot; Cabin guide", h1="MSC World America cabins and suites",
 short="MSC World America cabins",
 stats=[("31","cabin categories"),("323 sq ft","smallest Yacht Club suite"),("1,636 sq ft","largest suite"),("$453","cheapest 7-night")],
 lede="From a cozy ocean-view room to a two-story suite with its own whirlpool, here is how to choose your cabin on MSC World America.",
 pills=['Fares <b>from about $453</b> per person','<b>31</b> categories','Yacht Club suites'],
 body_html=_wac_body,
 price="$453", price_note="Double occupancy, cheapest seven-night sailing listed in late 2026. Suites and Yacht Club cost much more.",
 side=[("Ship","MSC World America"),("Homeport","Miami"),("Inside","3 categories"),("Ocean view","5 categories"),("Balcony","10 categories")],
 alt_h="Not sure which cabin?", alt_p="Tell me who is traveling and your budget, and I will pick the best category.",
 jump="Compare suites", itin_h="Yacht Club suites at a glance", itin_sub="Four suite types you can book on MSC World America. Sizes are approximate.",
 cards=[("323","sq ft","wa-yc-deluxe","Yacht Club Deluxe",["Balcony","Butler service","Yacht Club access"],"The smallest Yacht Club suite, with a balcony and access to the private lounge, restaurant and sundeck.","Category YC1"),
        ("829","sq ft","wa2-yc-duplex","Yacht Club Duplex",["Two floors","Whirlpool bath"],"Duplex suites run from 560 to 829 sq ft. Photo shows a sister-ship duplex.","Nine on MSC World America"),
        ("1,000","sq ft","wa-yc-owner","Yacht Club Royal",["Four on the ship","Large living area"],"About 1,000 square feet each. The Owner's Suite photo shows the style of the top category.","Royal suites, about 1,000 sq ft"),
        ("1,636","sq ft","wa-yc-owner-terrace","Owner's Suite",["Terrace","Whirlpool"],"The largest suites on the ship at about 1,539 and 1,636 sq ft, with a terrace whirlpool.","Category YC4")],
 mosaic=[("wa-studio","w2","Studio Ocean View cabin"),("wa-junior-aurea","h2","Junior Suite Aurea"),("wa-yc-deluxe","","Yacht Club Deluxe Suite"),("wa-yc-owner","w2","Owner's Suite bedroom"),("wa-yc-owner-terrace","","Owner's Suite terrace"),
         ("wa2-grand-aurea","w2","Grand Suite Aurea on MSC World Atlantic"),("wa2-yc-royal","h2","Royal Suite on MSC World Atlantic"),("wa2-yc-duplex2","","Duplex suite on MSC World Atlantic"),("wa2-yc-duplex","w2","Duplex suite whirlpool on MSC World Atlantic"),("wa-hero","","MSC World America at sea")],
 credit=_MXC+" Some photos show sister ship MSC World Atlantic.",
 faqs=[("How many cabin types does MSC World America have?","MSC World America has 31 cabin categories: three inside, five ocean-view, ten balcony, plus suites and Yacht Club suites. Six balcony categories face the sea and four face the World Promenade."),
  ("How big are the Yacht Club suites on MSC World America?","A Yacht Club Deluxe suite is about 323 square feet including the balcony. Duplex suites run from 560 to 829 square feet, Royal suites are about 1,000, and the two Owner's suites are about 1,539 and 1,636 square feet."),
  ("Which MSC World America cabin is cheapest?","Inside cabins on the cheapest sailings. Seven-night fares from Miami were listed from about $453 per person in late 2026."),
  ("Are balcony cabins on the Promenade a good idea?","They suit people who enjoy a lively view of the shops and bars, but they do not look at the ocean. Pick an outward-facing balcony if you want sunsets and quiet."),
  ("Does MSC offer accessible cabins?","Yes. MSC lists cabins adapted for guests with disabilities or reduced mobility in several categories on its newer ships. Tell me your needs and I will confirm the right category.")],
 related=_rel("cruises/msc-world-america-cabins-and-suites", _MX_EXTRA)))

# =====================================================================
# 3. MSC World America: dining, bars and kids
# =====================================================================
_wad_body = (
 '<h2>Eating on MSC World America: the short version</h2>'
 '<p class="big">You will not go hungry for free: five main dining rooms, two buffets and several casual spots are included, and the specialty restaurants are an optional upgrade.</p>'
 '<p>The ship has a lot of venues, so it helps to know which ones are in your fare. Below is the simple list, based on a recent ship review. MSC changes menus and prices, so treat the dollar figures as a guide.</p>'
 + mduo(("wa-bubbles","The Bubbles main restaurant with blue velvet chairs on MSC World America","Bubbles, one of the main dining rooms."),("wa-esagono","The Esagono Hexagon main restaurant with a wall of glass on MSC World America","Esagono/Hexagon, shared on Deck 6."))
 + '<div class="cf-two"><div class="cf-box yes"><h3>Included in your fare</h3><ul><li>Main dining rooms: Esagono and Hexagon, Bubbles, La Foglia</li><li>Les Dunes (162 seats) for higher-tier cabins</li><li>Buffets: La Brasserie and Il Mercato (homemade mozzarella and pizza)</li><li>La Boca Grill on the pool deck</li><li>Pizza &amp; Burger in the World Galleria</li></ul></div>'
 '<div class="cf-box no"><h3>Costs extra</h3><ul><li>Hola! Tacos &amp; Cantina, about $24.99 per person all you can eat</li><li>Eataly, about $55 per person fixed price</li><li>Butcher\'s Cut steakhouse</li><li>Paxos Greek seafood, packages from about $44.75</li><li>Kaito Teppanyaki about $55, Kaito Sushi about $40</li></ul></div></div>'
 '<p style="font-size:15px;color:var(--muted);margin-top:-8px">Some paid venues add an automatic 18% gratuity. The Yacht Club restaurant is for suite guests only.</p>'
 + mf("wa-paxos","Paxos On The Go counter with blue tiles on the World Promenade of MSC World America","Paxos On The Go.")
 + '<h2>Bars and lounges</h2>'
 '<p>Bars are spread across the ship, so there is a spot for every mood.</p>'
 '<div class="cf-chips"><span>Fizz Champagne Bar</span><span>The Gin Project</span><span>Elixir Mixology Bar</span><span>Masters of the Sea pub, with beer brewed on board</span><span>All-Stars Sports Bar</span><span>Dolce Vita Bar</span><span>Botanic Garden Bar</span><span>La Perla Bar at the main pool</span><span>Zen Bar at the adults-only pool</span><span>Panorama Lounge</span><span>Zest Juice Bar near the spa</span></div>'
 + mf("wa-harbour-bar","A bright counter and seating area at The Harbour Bar and Bites on MSC World America","The Harbour Bar &amp; Bites.")
 + '<h2>Kids on board: Doremiland and more</h2>'
 '<p>MSC\'s kids program is called <strong>Doremiland</strong>. On MSC World America it has indoor playrooms split by age group and a Lego room. The Harbour Aquapark and the Adventure Trail ropes course on the top deck are free, which keeps a family busy for a whole sea day.</p>'
 + mf("wa-mini-club","The honeycomb-themed mini club playroom with beanbags on MSC World America","The mini club.")
 + mfacts([("Free","Harbour Aquapark with four slides"),("Free","Adventure Trail ropes course"),("Free","Jaw Drop dry slide, 10 decks")])
 + '<p>Some activities cost extra: bumper cars at the Sportplex are about $7 a ride, and the Formula 1 simulator is about $12. A Fun Pass gives discounted credits for paid attractions. Check height and age rules for each ride.</p>'
 '<h2>Shows and nightlife</h2>'
 '<p>The <strong>World Theatre</strong> seats 1,153 and runs big productions, such as "Dirty Dancing: The Celebration" and "Odyssey", each about 35 minutes. The <strong>Panorama Lounge</strong> at the back seats 462, and the <strong>MSC Luna Park Arena</strong> hosts late-night disco and dance shows. The Loft has karaoke, comedy and dueling pianos. The casino is on Deck 7 and is smoke-free.</p>'
 + mtip("Good to know","Drinks, Wi-Fi and specialty meals are where cruise budgets grow. Ask me about the fare tier that includes a drink package and Wi-Fi.")
 + '<h2>What it adds up to</h2>'
 '<p>Seven-night fares on MSC World America start at about <strong>$453</strong> per person, which already includes most meals and the water park. A typical extra: a couple of specialty dinners for two can add $100 to $200, so decide ahead how many you want. Our <a href="/cruises/msc-world-america-from-miami/">main World America guide</a> has the routes and the full cost picture.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-world-america-dining-and-kids", crumb="MSC World America dining and kids",
 title="MSC World America Restaurants, Bars and Kids Clubs | Wonderlocity",
 desc="MSC World America dining guide: what is included, specialty restaurant prices, bars, Doremiland kids club and free water park. Fares from about $453.",
 hero="wa-esagono", hero_pos="50% 55%", hero_pos_m="45% 50%",
 kicker="MSC Cruises &middot; Food &amp; family", h1="MSC World America: restaurants, bars and kids",
 short="MSC World America food",
 stats=[("5","main dining rooms"),("2","buffets"),("6","specialty places"),("$453","cheapest 7-night")],
 lede="What is free, what costs extra, where to get a cocktail, and where the kids will spend their sea days on MSC World America.",
 pills=['Fares <b>from about $453</b> per person','Main meals <b>included</b>','Free water park'],
 body_html=_wad_body,
 price="$453", price_note="Double occupancy, seven nights from Miami. Main dining rooms, buffets and the water park are included.",
 side=[("Ship","MSC World America"),("Homeport","Miami"),("Hola! Tacos","About $24.99"),("Eataly","About $55"),("Kids club","Doremiland")],
 alt_h="Want dining packages priced?", alt_p="I can compare fare tiers with drinks and Wi-Fi included.",
 jump="See costs", itin_h="Specialty dining at a glance", itin_sub="Approximate per-person prices from a recent ship review. Menus and prices change.",
 cards=[("$24.99","per person","wa-harbour-bar","Hola! Tacos &amp; Cantina",["Mexican","All you can eat"],"Drinks cost extra.","Specialty, extra charge"),
        ("$55","per person","wa-esagono","Eataly",["Italian","Fixed menu"],"Some dishes carry extra charges.","Specialty, extra charge"),
        ("$44.75","per meal","wa-paxos","Paxos",["Greek seafood","Packages"],"Flat-fee packages start around this price, and many dishes cost extra.","Specialty, extra charge"),
        ("$55","per person","wa-bubbles","Kaito Teppanyaki",["Hibachi","Sushi about $40"],"Teppanyaki about $55 per person, Kaito Sushi about $40.","Specialty, extra charge")],
 mosaic=[("wa-bubbles","w2","The Bubbles restaurant"),("wa-esagono","h2","The Esagono Hexagon restaurant"),("wa-paxos","","Paxos On The Go"),("wa-harbour-bar","w2","The Harbour Bar and Bites"),("wa-mini-club","","The mini club"),
         ("wa-hero","w2","MSC World America at sea"),("wa-ocean-cay","h2","MSC World America at Ocean Cay"),("wa-junior-aurea","","A Junior Suite Aurea"),("wa-studio","w2","A Studio Ocean View cabin"),("wa-yc-deluxe","","A Yacht Club Deluxe Suite")],
 credit=_MXC,
 faqs=[("What food is included on MSC World America?","The main dining rooms (Esagono and Hexagon, Bubbles and La Foglia), the La Brasserie and Il Mercato buffets, La Boca Grill and Pizza and Burger are included in the fare."),
  ("Which restaurants on MSC World America cost extra?","Hola! Tacos and Cantina, Eataly, Butcher's Cut, Paxos, and Kaito Teppanyaki and Sushi are specialty venues with extra charges."),
  ("Is the water park on MSC World America free?","Yes. The Harbour Aquapark with four large slides, the Adventure Trail ropes course and the Jaw Drop dry slide are free. The Cliffhanger swing ride, bumper cars and Formula 1 simulator cost extra."),
  ("What kids club does MSC World America have?","Doremiland, with indoor playrooms split by age group and a Lego room. Check age ranges and hours before you sail."),
  ("Is there a service charge on MSC World America?","Yes. A daily service charge of about $16 to $20 per adult is added, with half price for ages 2 to 11 and none under 2.")],
 related=_rel("cruises/msc-world-america-dining-and-kids", _MX_EXTRA)))

# =====================================================================
# 4. MSC Seashore from Port Canaveral
# =====================================================================
_ss_body = (
 '<h2>MSC Seashore: the short version</h2>'
 '<p class="big">MSC Seashore is a big, colorful ship with a New York theme, a pirate water park and a base at Port Canaveral, about 45 minutes from Orlando International Airport.</p>'
 '<p>Seashore entered service in 2021 as the first ship of MSC\'s Seaside EVO class, an evolution of sister ships MSC Seaside and MSC Seaview. At 1,112 feet it is one of the longest ships MSC sails. Through the winter of 2026 to 2027 it runs round trips from Port Canaveral that range from three to fourteen nights, and in summer 2027 it sails short Bahamas cruises.</p>'
 + mf("seashore-ocean-cay","MSC Seashore docked at Ocean Cay in the Bahamas with blue water","MSC Seashore's first call at Ocean Cay MSC Marine Reserve. Photo credit: Conrad Schutt.",2000,1596).replace(" Photo: MSC Cruises.","")
 + mfacts([("170,412","gross tons"),("1,112 ft","long"),("19 decks","11 with cabins")])
 + '<h2>Seashore itineraries from Port Canaveral</h2>'
 '<p>Short cruises are the sweet spot for a first cruise or a long weekend. A <strong>three- or four-night Bahamas cruise</strong> visits Nassau and Ocean Cay. A <strong>seven-night</strong> sailing in October 2026 called at Nassau, Cozumel, Costa Maya and Ocean Cay. A <strong>ten-night</strong> sailing in November 2026 visited Nassau, Ocean Cay, Ocho Rios and Grand Cayman, and 11- and 14-night sailings run over the holidays. MSC publishes the final ports closer to sailing.</p>'
 + '<h2>Times Square at sea</h2>'
 '<p>The big show at the center of the ship is the <strong>Times Square</strong> atrium, which is built like a New York street. It holds the casino and the shopping arcade, a 9.5-foot replica of the Statue of Liberty and a 27.5-foot LED screen that shows the New York skyline. Restaurants are named after Manhattan places, such as the Manhattan restaurant.</p>'
 + mf("seashore-time-square","The Times Square atrium of MSC Seashore with an LED skyline wall and balconies","The Times Square atrium.")
 + mduo(("seashore-danza","A colorful hanging glass sculpture called Danza del Mare on MSC Seashore","Danza del Mare."),("seashore-danza2","The glass installation Danza del Mare seen from below with a spiral staircase on MSC Seashore","Looking up at Danza del Mare."),tall=True)
 + '<h2>Pirates Cove Aquapark and the pools</h2>'
 '<p>The top deck has <strong>Pirates Cove Aquapark</strong>, with waterslides, a ropes course, adventure trails and a pirate-ship theme. The dueling slides travel out over the side of the ship. There are four pools on board, and one has a retractable sunroof, so a pool day works even when the weather turns.</p>'
 + mf("seashore-aquapark","Pirates Cove Aquapark with a pirate ship, nets and water slides on MSC Seashore","Pirates Cove Aquapark.")
 + mf("seashore-long-island-pool","The Long Island pool with blue lighting and a big screen at dusk on MSC Seashore","The Long Island pool at dusk.")
 + '<h2>Kids and teens</h2>'
 '<p>MSC\'s kids clubs, called Doremiland, are included in the fare. Age groups are Baby Club (0 to 3), Mini Club (3 to 6), Junior Club (7 to 11), Young Club (12 to 14) and Teen Club (15 to 17). The Hall of Games has an F1 simulator, VR river rafting and an immersive XD theatre. Some of those cost extra, so check the current price list.</p>'
 + mtip("Planning with kids?","Ask me which Seashore cruise length suits your kids. Three- and four-night Bahamas cruises are a gentle first sailing.")
 + '<h2>Where to eat and drink</h2>'
 '<p>The Marketplace Buffet serves complimentary food from early morning to late night. The Chef\'s Court on Deck 8 holds HOLA! Tacos &amp; Cantina, Ocean Cay seafood, Butcher\'s Cut steakhouse, Kaito Teppanyaki, a sushi bar and a sports grill. Those are specialty restaurants and cost extra. Our <a href="/cruises/msc-seashore-restaurants-bars-nightlife/">Seashore restaurants and bars guide</a> has the photo tour.</p>'
 + mf("seashore-manhattan","The Manhattan restaurant dining room with green chairs and a New York skyline mural on MSC Seashore","The Manhattan restaurant.")
 + '<h2>Cabins and the Yacht Club</h2>'
 '<p>MSC Seashore has about 2,270 cabins in 21 categories. A few dozen suites have a private balcony with a whirlpool, and 50 aft suites have terraces and extended balconies. The <strong>MSC Yacht Club</strong> is a ship-within-a-ship with its own pool, restaurant, bar and around-the-clock service. MSC also offers cabins adapted for guests with disabilities or reduced mobility. Read more in our <a href="/cruises/msc-yacht-club-guide/">Yacht Club guide</a>.</p>'
 + mduo(("seashore-balcony","A deluxe balcony cabin adapted for guests with reduced mobility on MSC Seashore","A Deluxe Balcony adapted for guests with disabilities or reduced mobility."),("seashore-yc-interior","A Yacht Club Interior Suite with a large bed and a sofa on MSC Seashore","A Yacht Club Interior Suite."))
 + '<h2>How much does an MSC Seashore cruise cost?</h2>'
 '<p>CruiseMapper lists three-night sailings from about <strong>$196</strong> per person and four-night sailings from about $190, with the lowest published fare around $175. A seven-night cruise in November 2026 started near $705, a ten-night near $880, and a 14-night over the holidays near $1,571. All are for two sharing a cabin and exclude taxes, service charges and extras. Port Canaveral parking, if you drive, is extra too.</p>'
 '<h2>Who should book MSC Seashore</h2>'
 '<p>Pick it if you want a short, lively Bahamas cruise from Orlando\'s port, a water park, and a ship with a lot of personality. Families, friend groups and anyone adding a cruise to a theme-park trip fit well. Skip it if you want a small, quiet ship. Tell me your dates and I will compare it with other Port Canaveral options, such as <a href="/cruises/carnival-mardi-gras-from-port-canaveral/">Carnival Mardi Gras</a>.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-seashore-from-port-canaveral", crumb="MSC Seashore from Port Canaveral",
 title="MSC Seashore Cruise From Port Canaveral: Itinerary, Cost, Tips | Wonderlocity",
 desc="MSC Seashore from Port Canaveral near Orlando: 3 to 14 night cruises, Ocean Cay, Pirates Cove Aquapark, Times Square atrium and fares from about $190.",
 hero="seashore-long-island-pool", hero_pos="50% 62%", hero_pos_m="50% 60%",
 kicker="MSC Cruises &middot; Port Canaveral, Florida", h1="MSC Seashore from Port Canaveral",
 short="MSC Seashore",
 stats=[("170,412","gross tons"),("1,112 ft","long"),("19","decks"),("4,560+","guests")],
 lede="A New York-themed ship with a pirate water park and a short ride from Orlando. Here is what an MSC Seashore cruise looks like and what it costs.",
 pills=['Fares <b>from about $190</b> per person','<b>3 to 14</b> nights','Nassau &amp; Ocean Cay'],
 scores=[("Family fun",5,"Pirates Cove Aquapark, F1 simulator, games"),("Kids clubs",5,"Doremiland from babies to teens"),("Dining variety",4,"Free buffet, five specialty restaurants"),("Nightlife &amp; shows",4,"Casino, theater, bars, Times Square atrium"),("Pools &amp; beach vibe",4,"Four pools, one with a retractable roof"),("Quiet time",3,"Yacht Club and aft suites offer retreats")],
 body_html=_ss_body,
 price="$190", price_note="Double occupancy. Short cruises from about $190, seven nights from about $705, ten nights from about $880.",
 side=[("Ship","MSC Seashore"),("Homeport","Port Canaveral"),("Length","3 to 14 nights"),("Goes to","Bahamas &amp; Caribbean"),("Private island","Ocean Cay")],
 alt_h="Flying into Orlando?", alt_p="The port is about 45 minutes from the airport. I can plan the cruise and park days together.",
 jump="See itineraries", itin_h="MSC Seashore cruises from Port Canaveral", itin_sub="From a long weekend to a Caribbean voyage. Ports can change, so ask for the live itinerary.",
 cards=[("4","nights","seashore-ocean-cay","Bahamas getaway",["Nassau","Ocean Cay"],"A short cruise with a day in Nassau and a beach day at MSC's private island.","Frequent departures through 2027"),
        ("7","nights","seashore-long-island-pool","Caribbean week",["Nassau","Cozumel","Costa Maya","Ocean Cay"],"An October 2026 sailing visited these ports.","Example sailing October 18, 2026"),
        ("10","nights","seashore-aquapark","Longer Caribbean",["Nassau","Ocean Cay","Ocho Rios","Grand Cayman"],"A November 2026 sailing called at these four ports.","Example sailing November 19, 2026")],
 mosaic=[("seashore-time-square","w2","The Times Square atrium"),("seashore-aquapark","h2","Pirates Cove Aquapark"),("seashore-hola","","Hola! Tacos and Cantina"),("seashore-long-island-pool","w2","Long Island pool at dusk"),("seashore-sports-bar","","The sports bar"),
         ("seashore-yc-pool","w2","The Yacht Club pool"),("seashore-danza","h2","Danza del Mare glass installation"),("seashore-cocktail-bar","","The cocktail bar"),("seashore-manhattan","w2","The Manhattan restaurant"),("seashore-yc-grand","","A Yacht Club Grand Suite")],
 credit=_MXC,
 faqs=[("Where does MSC Seashore sail from?","MSC Seashore is based at Port Canaveral, Florida, about 45 minutes east of Orlando International Airport, for the 2026 to 2027 season. CruiseMapper lists Miami departures from November 2027."),
  ("How much does an MSC Seashore cruise cost?","CruiseMapper lists three-night sailings from about $196 and four-night sailings from about $190 per person for two sharing a cabin. A seven-night cruise in November 2026 started near $705 and a ten-night near $880. Taxes, service charges and extras are additional."),
  ("What does MSC Seashore visit?","Short cruises visit Nassau and Ocean Cay. Longer sailings in late 2026 visited ports such as Cozumel, Costa Maya, Ocho Rios and Grand Cayman. Check your sailing for the final ports."),
  ("Is MSC Seashore good for kids?","Yes. Kids and teen clubs are included in the fare, and there is a water park, an F1 simulator, VR river rafting and an XD theatre. Some attractions cost extra."),
  ("What is Pirates Cove Aquapark?","It is the water park on the top deck, with waterslides, a ropes course, adventure trails and a pirate-ship theme. Dueling slides go out over the side of the ship."),
  ("Can I drive to Port Canaveral?","Yes, it is an easy drive from Orlando. Check current parking rates on the port's website, and plan to fly in the day before if you travel from far away.")],
 related=_rel("cruises/msc-seashore-from-port-canaveral", [("Cruises from Orlando","/cruises/cruises-from-orlando-port-canaveral/"),("Carnival Mardi Gras","/cruises/carnival-mardi-gras-from-port-canaveral/"),("Family cruise packing list","/essentials/family-cruise-packing-list/")]))) 

# =====================================================================
# 5. MSC Seashore restaurants, bars, nightlife
# =====================================================================
_ssd_body = (
 '<h2>Eating and drinking on MSC Seashore: the short version</h2>'
 '<p class="big">Seashore is built around a New York idea, so many venues are named after Manhattan, and there is a restaurant or bar for almost every mood.</p>'
 '<p>The details below come from reviews of the ship, and MSC changes menus and shows, so confirm what is on offer for your sailing.</p>'
 + mf("seashore-manhattan","The Manhattan restaurant with green chairs, white tablecloths and a city skyline mural on MSC Seashore","The Manhattan restaurant.")
 + '<h2>Free food: the Marketplace Buffet and main dining rooms</h2>'
 '<p>The Marketplace Buffet serves complimentary food from early morning to late night, with indoor and outdoor seating. The main restaurants, such as Manhattan, are included in the fare too. Restaurant names follow Manhattan places, such as Tribeca and Central Park.</p>'
 '<h2>Specialty dining on Deck 8</h2>'
 '<p>The Chef\'s Court on Deck 8 holds the specialty restaurants, which cost extra: HOLA! Tacos &amp; Cantina, Ocean Cay seafood, Butcher\'s Cut steakhouse, Kaito Teppanyaki, a sushi bar and a sports grill. Ask for current prices when you book.</p>'
 + mduo(("seashore-hola","The colorful Hola Tacos and Cantina with yellow chairs and papel picado flags on MSC Seashore","Hola! Tacos &amp; Cantina."),("seashore-sports-bar","The sports bar with TV screens, a long bar and a punching bag on MSC Seashore","The sports bar."))
 + '<h2>Cocktails and lounges</h2>'
 '<p>The ship has a big bar program, with lounges that range from a green, garden-style cocktail bar to sports bars with big screens and a lively atrium. Mix a drink before dinner, listen to music after, and choose a different spot each night.</p>'
 + mf("seashore-cocktail-bar","A cocktail bar with green patterned floor and yellow and green armchairs on MSC Seashore","One of Seashore's cocktail bars.")
 + '<h2>Times Square and the casino</h2>'
 '<p>The Times Square atrium holds the casino and the shopping arcade, beneath a 27.5-foot LED screen that shows the New York skyline. The casino covers about 12,227 square feet and is a favorite after-dinner stop for adults.</p>'
 + mf("seashore-time-square","Looking down on the Times Square atrium of MSC Seashore with bright lights and balconies","The Times Square atrium.")
 + mf("seashore-casino","The MSC Signature Casino with red carpet and a chandelier on MSC Seashore","The MSC Signature Casino.")
 + '<h2>Shows and evening entertainment</h2>'
 '<p>At launch, Seashore had full-scale productions in the Madison Theatre, three shows each evening, plus Le Cabaret Rouge, a lounge inspired by a 1920s French cabaret. Shows change often, so ask for the current schedule.</p>'
 + mtip("Planning a special night?","If you want specialty dinners on the same night as a show, book the restaurant early. I can help you plan the order.")
 + '<h2>What it costs</h2>'
 '<p>Three- and four-night cruises from Port Canaveral start at about <strong>$190</strong> per person, and a seven-night sailing near $705 (CruiseMapper, late 2026). Meals in the buffet and main dining rooms are included, while specialty restaurants and most drinks cost extra. See our <a href="/cruises/msc-seashore-from-port-canaveral/">MSC Seashore guide</a> for itineraries.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-seashore-restaurants-bars-nightlife", crumb="MSC Seashore restaurants and bars",
 title="MSC Seashore Restaurants, Bars and Nightlife | Wonderlocity",
 desc="MSC Seashore food and nightlife in photos: Manhattan restaurant, Hola! Tacos, sports bar, cocktail bar, casino and Times Square. Fares from about $190.",
 hero="seashore-time-square", hero_pos="50% 55%", hero_pos_m="50% 50%",
 kicker="MSC Cruises &middot; Food &amp; nightlife", h1="MSC Seashore: restaurants, bars and nightlife",
 short="MSC Seashore food",
 stats=[("Free","buffet from early to late"),("5","specialty restaurants"),("12,227","sq ft casino"),("$190","cheapest cruise")],
 lede="A photo tour of where to eat, drink and play after dark on MSC Seashore, from the Manhattan restaurant to the Times Square casino.",
 pills=['Fares <b>from about $190</b> per person','Free <b>buffet</b>','Casino &amp; shows'],
 body_html=_ssd_body,
 price="$190", price_note="Double occupancy, four nights from Port Canaveral. Specialty dining and drinks cost extra.",
 side=[("Ship","MSC Seashore"),("Homeport","Port Canaveral"),("Free","Buffet, main dining"),("Extra","Specialty dining, drinks"),("Casino","About 12,227 sq ft")],
 alt_h="Want a short cruise from Orlando?", alt_p="I can plan flights, hotel and the cruise together.",
 jump="", itin_h="", itin_sub="",
 mosaic=[("seashore-hola","w2","Hola! Tacos and Cantina"),("seashore-manhattan","h2","The Manhattan restaurant"),("seashore-sports-bar","","The sports bar"),("seashore-cocktail-bar","w2","A cocktail bar"),("seashore-casino","","The Signature Casino"),
         ("seashore-time-square","w2","Times Square atrium"),("seashore-danza","h2","Danza del Mare"),("seashore-long-island-pool","","Long Island pool"),("seashore-aquapark","w2","Pirates Cove Aquapark"),("seashore-yc-pool","","The Yacht Club pool")],
 credit=_MXC,
 faqs=[("Is food included on MSC Seashore?","The Marketplace Buffet and the main dining rooms are included in the fare. Specialty restaurants and most drinks cost extra."),
  ("What specialty restaurants does MSC Seashore have?","On Deck 8 there is HOLA! Tacos and Cantina, Ocean Cay seafood, Butcher's Cut steakhouse, Kaito Teppanyaki, a sushi bar and a sports grill."),
  ("Does MSC Seashore have a casino?","Yes, about 12,227 square feet, in the Times Square atrium area."),
  ("Are there shows on MSC Seashore?","Yes. At launch there were full-scale productions in the Madison Theatre and a cabaret lounge. Shows change, so ask for the current schedule.")],
 related=_rel("cruises/msc-seashore-restaurants-bars-nightlife", _MX_EXTRA)))

# =====================================================================
# 6. MSC Seaside from Miami
# =====================================================================
_sd_body = (
 '<h2>MSC Seaside: the short version</h2>'
 '<p class="big">MSC Seaside is a sun-loving ship with glass walkways over the water, and it sails short Bahamas cruises from Miami.</p>'
 '<p>Seaside was delivered in late 2017 and was MSC\'s first ship built for the North American market. Its design puts guests close to the sea, with an outdoor promenade, glass-floored walkways and a big sun deck. In 2026 and 2027 it sails round trips from PortMiami, mostly three, four and seven nights.</p>'
 + mf("seaside-sea","MSC Seaside sailing fast with a white wake on dark blue water","MSC Seaside at sea.",2000,1540)
 + mfacts([("153,516","gross tons"),("1,060 ft","long"),("19 decks","16 open to guests")])
 + '<h2>Where MSC Seaside goes from Miami</h2>'
 '<p>Short cruises are the best fit for this ship. A <strong>four-night Bahamas cruise</strong> in May 2027, for example, visits Nassau and then MSC\'s private island Ocean Cay before returning to Miami. Three-night cruises are on the schedule too, along with seven-night sailings and a few longer voyages. The ship sails from Miami through summer 2027 on three- and four-night Bahamas routes.</p>'
 + '<h2>Glass bridges and the Bridge of Sighs</h2>'
 '<p>Seaside\'s signature feature is how it lets you walk over the water. The <strong>Bridge of Sighs</strong> is a glass-floored walkway above the stern, and two glass-floored <strong>Infinity Bridges</strong> run along the promenade. If you like a little thrill, these are great photo spots.</p>'
 + mduo(("seaside-bridge-of-sighs","The glass-floored Bridge of Sighs walkway above the wake of MSC Seaside","The Bridge of Sighs."),("seaside-infinity-bridge","The glass Infinity Bridge walkway on MSC Seaside with the ocean below","The Infinity Bridge."))
 + '<h2>Pools and the Miami Beach sun deck</h2>'
 '<p>At the stern, under a retractable magrodome, there is a quartet of pools, along with a public sun deck styled after Miami Beach. The Yacht Club has its own private pool deck.</p>'
 + mf("seaside-pool","The South Beach pool deck with the ship's stern towering behind on MSC Seaside","The pool deck.")
 + mf("seaside-aerial","Aerial view of MSC Seaside sailing on a deep blue sea","MSC Seaside from above.")
 + '<h2>Kids and teens: Doremiland</h2>'
 '<p>Doremiland is MSC\'s kids program. On Seaside it includes zones with Chicco and Lego branding, where kids can even get 3D-printed designs. There is a club for tweens and teens too.</p>'
 + mduo(("seaside-lego-club","A bright Lego mini club with colorful shelves on MSC Seaside","The Lego mini club."),("seaside-young-club","The Young Club with a table football and touch screens on MSC Seaside","The Young Club."))
 + '<h2>Chocolate, casino and a gym with a view</h2>'
 '<p>The <strong>Venchi Chocolate Bar</strong> has a wall of liquid chocolate, and two other spots serve Venchi gelato. The Miami Casino is smoke-free. The MSC Gym by Technogym has ocean views, and the Aurea Spa offers a whirlpool, sauna, steam bath, salt room and snow room.</p>'
 + mf("seaside-venchi","The Venchi chocolate shop with a Christmas tree made of chocolate and a long counter on MSC Seaside","The Venchi 1878 Chocolate Bar.")
 + mduo(("seaside-casino","The Miami Casino with slot machines and a gold tiger-print carpet on MSC Seaside","The Miami Casino."),("seaside-gym","The MSC Gym by Technogym with rows of treadmills and ocean windows on MSC Seaside","The MSC Gym by Technogym."))
 + '<h2>The atrium and the Yacht Club</h2>'
 '<p>The atrium has Swarovski crystal stairs and mirrored surfaces. The <strong>MSC Yacht Club</strong> is the ship\'s private area for suite guests, with a dedicated restaurant and its own pool deck. See our <a href="/cruises/msc-yacht-club-guide/">Yacht Club guide</a> for what it includes.</p>'
 + mduo(("seaside-atrium","The multi-deck atrium of MSC Seaside with shining stairs and shops","The atrium."),("seaside-yc-pool","The private Yacht Club pool with the ship rail and blue water on MSC Seaside","The Yacht Club pool."))
 + '<h2>How much does an MSC Seaside cruise cost?</h2>'
 '<p>CruiseMapper lists Seaside sailings from Miami starting at about <strong>$199</strong> per person for the shortest cruises, and a seven-night sailing at the end of November 2026 from about $267. Longer voyages, such as a 14-night sailing at Christmas, start around $1,870. These are for two sharing a cabin and do not include taxes, service charges or extras.</p>'
 '<h2>Who should book MSC Seaside</h2>'
 '<p>Pick it if you want a short, affordable Bahamas cruise from Miami, with a beach day at Ocean Cay and a ship full of photo spots. It suits first-time cruisers, long-weekend travelers and families with school-age kids. Skip it if you want a brand-new ship, since Seaside dates from 2017, or if you want a long Caribbean itinerary. Tell me your dates and I will compare it with other Miami sailings, such as <a href="/cruises/msc-world-america-from-miami/">MSC World America</a> or <a href="/cruises/carnival-celebration-from-miami/">Carnival Celebration</a>.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-seaside-from-miami", crumb="MSC Seaside from Miami",
 title="MSC Seaside Cruise From Miami: Itinerary, Cost, Tips | Wonderlocity",
 desc="MSC Seaside from Miami: 3, 4 and 7 night Bahamas and Caribbean cruises, Ocean Cay, glass Bridge of Sighs, pools and fares from about $199.",
 hero="seaside-sea", hero_pos="50% 55%", hero_pos_m="55% 55%",
 kicker="MSC Cruises &middot; Miami, Florida", h1="MSC Seaside from Miami",
 short="MSC Seaside",
 stats=[("153,516","gross tons"),("1,060 ft","long"),("19","decks"),("4,134+","guests")],
 lede="A sun-loving ship with glass walkways over the sea, built for short, affordable Bahamas cruises from Miami.",
 pills=['Fares <b>from about $199</b> per person','<b>3, 4 and 7</b> nights','Nassau &amp; Ocean Cay'],
 scores=[("Family fun",4,"Pools, Lego club, glass bridges"),("Kids clubs",4,"Doremiland with Chicco and Lego zones"),("Dining variety",4,"Buffet, main dining rooms, specialty restaurants"),("Nightlife &amp; shows",4,"Casino, theater, lounges"),("Pools &amp; beach vibe",4,"Four stern pools and a Miami Beach sun deck"),("Quiet time",3,"Yacht Club has its own private pool deck")],
 body_html=_sd_body,
 price="$199", price_note="Double occupancy. Short cruises from about $199, seven nights from about $267 in late 2026.",
 side=[("Ship","MSC Seaside"),("Homeport","Miami (PortMiami)"),("Length","3, 4 and 7 nights"),("Goes to","Bahamas &amp; Caribbean"),("Private island","Ocean Cay")],
 alt_h="Planning around Miami?", alt_p="I can plan flights, a pre-cruise hotel and the cruise together.",
 jump="See itineraries", itin_h="MSC Seaside cruises from Miami", itin_sub="Short Bahamas cruises are the core of the schedule. Ask for live prices on your dates.",
 cards=[("3","nights","seaside-aerial","Weekend Bahamas",["Bahamas"],"A quick getaway, the cheapest way to try MSC. Check the ports for your sailing.","Departures through 2027"),
        ("4","nights","seaside-pool","Bahamas with Ocean Cay",["Nassau","Ocean Cay"],"A May 2027 sailing calls at Nassau and Ocean Cay.","Example sailing May 3, 2027"),
        ("7","nights","seaside-sea","Week at sea",["Nassau","Ocean Cay"],"A seven-night sailing from the end of November 2026 listed from about $267.","Example sailing November 30, 2026")],
 mosaic=[("seaside-bridge-of-sighs","w2","The glass Bridge of Sighs"),("seaside-stern-aerial","h2","MSC Seaside from above"),("seaside-venchi","","The Venchi chocolate bar"),("seaside-lego-club","w2","The Lego mini club"),("seaside-gym","","The MSC gym"),
         ("seaside-infinity-bridge","w2","The glass Infinity Bridge"),("seaside-atrium","h2","The atrium"),("seaside-casino2","","The Miami Casino"),("seaside-yc-pool","w2","The Yacht Club pool"),("seaside-young-club","","The Young Club")],
 credit=_MXC,
 faqs=[("Where does MSC Seaside sail from?","MSC Seaside is based at PortMiami in Miami, Florida. It runs mostly three-, four- and seven-night round trips, with a few longer voyages."),
  ("How much does an MSC Seaside cruise cost?","CruiseMapper lists sailings from about $199 per person for the shortest cruises, and a seven-night cruise at the end of November 2026 from about $267. A 14-night Christmas sailing started around $1,870. Taxes and extras are additional."),
  ("What does MSC Seaside visit?","Short cruises visit Nassau and Ocean Cay, MSC's private island in the Bahamas. Longer sailings may visit other Caribbean ports, so check your sailing."),
  ("What is the Bridge of Sighs on MSC Seaside?","It is a glass-floored walkway above the stern of the ship. Two glass-floored Infinity Bridges also run along the promenade."),
  ("Is MSC Seaside good for kids?","Yes. Doremiland has zones with Chicco and Lego branding, and there are clubs for older kids and teens. Check age ranges and hours before you sail."),
  ("Is MSC Seaside an older ship?","It entered service in late 2017, so it is not the newest in the fleet. If you want a newer ship, look at MSC World America.")],
 related=_rel("cruises/msc-seaside-from-miami", _MX_EXTRA)))

# =====================================================================
# 7. MSC Yacht Club guide
# =====================================================================
_yc_body = (
 '<h2>MSC Yacht Club: the short version</h2>'
 '<p class="big">MSC Yacht Club is a ship-within-a-ship: a private area of suites with its own lounge, restaurant, sundeck and pool, and a butler on call around the clock.</p>'
 '<p>It is MSC\'s top-tier experience, available on ships such as MSC World America, MSC Seashore, MSC Seaside, MSC Grandiosa and MSC World Atlantic. Guests get priority access and a quieter space, away from the crowds of a big ship. It costs several times an inside cabin, so it is worth knowing exactly what you are paying for.</p>'
 + mf("seashore-yc-pool","The private Yacht Club pool and sun loungers on MSC Seashore with the ocean behind","The Yacht Club pool on MSC Seashore.")
 + '<h2>What is included</h2>'
 '<p>The list below is based on a review of MSC World America. Perks vary a little by ship, so confirm yours.</p>'
 '<div class="cf-two"><div class="cf-box yes"><h3>Yacht Club perks</h3><ul><li>Private lounge with a bar (Top Sail Lounge on MSC World America)</li><li>Private restaurant and sundeck with pool and whirlpool</li><li>24-hour butler service</li><li>Priority access and a dedicated lounge</li><li>Premium drink package</li><li>Thermal spa area access</li><li>The fastest Wi-Fi, for up to two devices per person</li><li>Espresso drink makers in the suites</li></ul></div>'
 '<div class="cf-box no"><h3>Not the same as every suite</h3><ul><li>Grand suites outside the Yacht Club have fewer perks</li><li>The Yacht Club restaurant is for suite guests only</li><li>Specialty restaurants and excursions still cost extra</li><li>Ocean Cay cabanas are booked separately</li></ul></div></div>'
 + '<h2>The suites: what you sleep in</h2>'
 '<p>Yacht Club suites come in several types: Interior, Deluxe, Royal, Duplex and Owner\'s. On MSC Seashore, the ship has Interior, Deluxe, Royal and Owner\'s suites. Here are examples across the fleet.</p>'
 + mduo(("seashore-yc-interior","A Yacht Club Interior Suite with a big bed and sofa on MSC Seashore","A Yacht Club Interior Suite on MSC Seashore."),("seashore-yc-grand","A Yacht Club Grand Suite adapted for guests with reduced mobility on MSC Seashore","A Yacht Club Grand Suite adapted for guests with disabilities or reduced mobility."))
 + mduo(("wa-yc-deluxe","A Yacht Club Deluxe Suite with a balcony on MSC World America","A Deluxe Suite on MSC World America."),("wa-yc-owner","A Yacht Club Owner's Suite with a large bedroom on MSC World America","An Owner's Suite on MSC World America."))
 + '<table class="cf-zones"><tr><th>Suite on MSC World America</th><th>Size</th><th>Count</th></tr>'
 '<tr><td>Deluxe</td><td>About 323 sq ft with balcony</td><td>Smallest Yacht Club suite</td></tr>'
 '<tr><td>Duplex</td><td>560 to 829 sq ft</td><td>Nine, two floors each</td></tr>'
 '<tr><td>Royal</td><td>About 1,000 sq ft</td><td>Four</td></tr>'
 '<tr><td>Owner\'s</td><td>About 1,539 and 1,636 sq ft</td><td>Two</td></tr></table>'
 + mf("wa2-yc-royal","A Yacht Club Royal Suite living room on MSC World Atlantic","A Royal Suite on sister ship MSC World Atlantic.")
 + '<h2>Yacht Club on other ships</h2>'
 + mduo(("grandiosa-yc-suite","A Yacht Club Deluxe Suite on MSC Grandiosa adapted for guests with reduced mobility","A Yacht Club Deluxe Suite on MSC Grandiosa, adapted for guests with disabilities or reduced mobility."),("seaside-yc-pool","The Yacht Club pool deck on MSC Seaside","The Yacht Club pool on MSC Seaside."))
 + '<p>On MSC Seaside the Yacht Club has a dedicated restaurant and a private pool deck. On MSC Seashore it has its own pool, a restaurant, a bar and 24-hour service.</p>'
 + '<h2>Ocean Cay with Yacht Club</h2>'
 '<p>Yacht Club guests can book a cabana at Ocean Cay, MSC\'s private island, and the island has a Yacht Club beach called Ocean House Beach, which faces the ocean and can be rough. A 2024 visitor report said Yacht Club guests also get towels and a lunch at Ocean House included. Regular beach cabanas for up to six start around $249, and Yacht Club cabanas have separate fees. Check what your package includes.</p>'
 + mf("wa-ocean-cay","MSC World America docked beside the beaches and lighthouse of Ocean Cay","Ocean Cay, MSC's private island in the Bahamas.",2000,1700)
 + '<h2>How much does Yacht Club cost?</h2>'
 '<p>As a sample from a recent review of an October MSC World America sailing, per person for two sharing: interior about $645, ocean-view and balcony about $935, suites about $1,845 and Yacht Club about <strong>$3,435</strong>. Real fares move with the season, but the gap shows what to expect: Yacht Club is several times the cost of an inside cabin. For the money, you get space, service and a calm area, plus drinks, Wi-Fi and spa access that would cost extra elsewhere.</p>'
 + mtip("Is it worth it?","If you drink, use Wi-Fi, want a quiet pool and will spend time in your suite, much of the premium is paid back by what is included. If you plan to be out on deck and in ports all day, a balcony cabin is usually better value.")
 + '<h2>Who should book MSC Yacht Club</h2>'
 '<p>Honeymooners, anniversary trips, multigenerational groups that want space, and anyone who finds big ships overwhelming. Skip it if you want the lowest price or if you rarely use ship amenities. Tell me the ship, the dates and your budget, and I will compare a Yacht Club suite with a balcony cabin and a drinks package.</p>'
 + _MX_NOTE)

mx_page(dict(
 slug="cruises/msc-yacht-club-guide", crumb="MSC Yacht Club guide",
 title="MSC Yacht Club Guide: Perks, Suites, Cost, Is It Worth It? | Wonderlocity",
 desc="MSC Yacht Club explained: private lounge, pool, butler service, suite types and sizes, Ocean Cay perks and sample prices on MSC World America and more.",
 hero="seashore-yc-pool", hero_pos="50% 55%", hero_pos_m="50% 55%",
 kicker="MSC Cruises &middot; Ship-within-a-ship", h1="MSC Yacht Club: is the VIP section worth it?",
 short="MSC Yacht Club",
 stats=[("24/7","butler service"),("323 sq ft","smallest suite"),("1,636 sq ft","largest suite"),("5","MSC ships shown")],
 lede="A private pool, a butler and a quiet corner of a big ship. Here is what MSC Yacht Club includes, what the suites look like and what it costs.",
 pills=['Sample fare <b>about $3,435</b> per person','<b>Private</b> pool and lounge','Butler service'],
 body_html=_yc_body,
 price_label="Sample Yacht Club fare",
 price="$3,435", price_note="Double occupancy, from a review of an October MSC World America sailing. Check live prices for your dates.",
 side=[("Ships","World America, Seashore, Seaside, Grandiosa"),("Private area","Lounge, restaurant, pool"),("Service","24-hour butler"),("Wi-Fi","Fastest tier"),("Drinks","Premium package")],
 alt_h="Want a Yacht Club quote?", alt_p="I can compare Yacht Club suites with a balcony cabin and a drinks package.",
 jump="Compare suites", itin_h="Yacht Club suites on MSC World America", itin_sub="Approximate sizes from a recent ship review.",
 cards=[("323","sq ft","wa-yc-deluxe","Deluxe",["Balcony","Smallest suite"],"The entry point into the Yacht Club, with a balcony.","Category YC1"),
        ("829","sq ft","wa2-yc-duplex","Duplex",["Two floors","Whirlpool bath"],"Duplex suites run 560 to 829 sq ft. Photo shows a sister-ship duplex.","Nine on MSC World America"),
        ("1,000","sq ft","wa2-yc-royal","Royal",["Four on the ship","Large living area"],"About 1,000 square feet. Photo shows a Royal Suite on sister ship MSC World Atlantic.","Royal suites"),
        ("1,636","sq ft","wa-yc-owner-terrace","Owner's",["Terrace","Whirlpool"],"The biggest suites, about 1,539 and 1,636 sq ft, some with a terrace whirlpool.","Category YC4")],
 mosaic=[("seashore-yc-pool","w2","The Yacht Club pool on MSC Seashore"),("wa-yc-owner-terrace","h2","Terrace whirlpool of an Owner's Suite"),("seashore-yc-interior","","A Yacht Club Interior Suite"),("wa-yc-deluxe","w2","A Deluxe Suite on MSC World America"),("grandiosa-yc-suite","","A suite on MSC Grandiosa"),
         ("wa2-yc-duplex","w2","A Duplex Suite on MSC World Atlantic"),("seaside-yc-pool","h2","The Yacht Club pool on MSC Seaside"),("wa-yc-owner","","An Owner's Suite"),("wa2-yc-royal","w2","A Royal Suite on MSC World Atlantic"),("seashore-yc-grand","","A Yacht Club Grand Suite")],
 credit=_MXC+" Some photos show sister ship MSC World Atlantic.",
 faqs=[("What is MSC Yacht Club?","It is MSC's ship-within-a-ship: a private area of suites with its own lounge, restaurant, sundeck and pool, plus 24-hour butler service and priority access."),
  ("What is included in MSC Yacht Club?","On MSC World America it includes a private lounge and restaurant, a sundeck with a pool and whirlpool, butler service, a premium drink package, thermal area access and fast Wi-Fi for up to two devices per person. Perks vary by ship."),
  ("How much does MSC Yacht Club cost?","As a sample from a review of an October MSC World America sailing, Yacht Club was about $3,435 per person, versus about $645 for an interior cabin. Prices vary by ship, season and suite."),
  ("Which MSC ships have a Yacht Club?","MSC World America, MSC Seashore, MSC Seaside, MSC Grandiosa and MSC World Atlantic all have one, among others."),
  ("Do Yacht Club guests get anything at Ocean Cay?","They can book a Yacht Club cabana, and a 2024 visitor report said they also get towels and a lunch at Ocean House. Confirm what your package includes."),
  ("Is Yacht Club good for kids?","Families can book Yacht Club suites. Check which suite types sleep your whole group and any rules for children on your ship.")],
 related=_rel("cruises/msc-yacht-club-guide", _MX_EXTRA)))
