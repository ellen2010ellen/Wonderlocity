# Royal Caribbean feature articles (Icon of the Seas, Star of the Seas, Thrill Island guide).
# Executed from build.py after msc_articles.py (shares globals and the .mx brochure theme). Photos: Royal Caribbean International (img/rci/).
from PIL import Image as _PILImage
_IMGD = 'rci'

def _rsz(name):
    try:
        return _PILImage.open(os.path.join(ROOT, "img", _IMGD, name + ".jpg")).size
    except Exception:
        return (1400, 933)

def _ri(name, alt):
    w, h = _rsz(name)
    return '<img src="/img/'+_IMGD+'/'+name+'.jpg" alt="'+alt+'" loading="lazy" width="'+str(w)+'" height="'+str(h)+'">'

def rf(name, alt, cap):
    return '<figure>'+_ri(name,alt)+'<figcaption>'+cap+' Photo: Royal Caribbean International.</figcaption></figure>'

def rduo(a, b, tall=False):
    out = '<div class="cf-duo mx-duo'+(' tall' if tall else '')+'">'
    for name, alt, cap in (a, b):
        out += '<figure>'+_ri(name,alt)+'<figcaption>'+cap+' Photo: Royal Caribbean International.</figcaption></figure>'
    return out+'</div>'

def rtrio(a, b, c):
    out = '<div class="mx-trio">'
    for name, alt, cap in (a, b, c):
        out += '<figure>'+_ri(name,alt)+'<figcaption>'+cap+'</figcaption></figure>'
    return out+'</div>'

_RX_NOTE = '<p><em>Details last checked in December 2026. Royal Caribbean changes schedules, venues and prices, so confirm everything before you book.</em></p>'
_RX_CREDIT = "All photos: Royal Caribbean International."

def rx_page(c):
    slug = c["slug"]; url = "https://wonderlocity.com/"+slug+"/"
    crumbs_l = [("Home","/"),("Cruises","/cruises/"),(c["crumb"],None)]
    h = '<div class="mx"><section class="cf-hero phero" style="background-image:url(\'/img/'+_IMGD+'/'+c["hero"]+'.jpg\');background-position:'+c["hero_pos"]+';--hero-m:'+c["hero_pos_m"]+'"><div class="wrap inner">'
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
            h += '<div class="cf-trip"><div class="ph" style="background-image:url(\'/img/'+_IMGD+'/'+ph+'.jpg\')"></div><div class="b"><span class="tag">'+tag+'</span><div class="nights">'+n+' <small>'+u+'</small></div><div class="chips">'+"".join("<span>"+p+"</span>" for p in ports)+'</div><p>'+desc+'</p><p class="when">'+when+'</p><a class="btn btn-green" href="/contact/">Get this priced</a></div></div>'
        h += '</div></div></section>'
    h += '<section class="cf-gal"><div class="wrap"><h2>'+c.get("gal_h","Photo tour")+'</h2><div class="cf-mosaic ten">'
    for nm,cls,alt in c["mosaic"]:
        h += '<figure class="'+cls+'">'+_ri(nm,alt)+'</figure>'
    h += '</div><p class="cf-credit">'+c["credit"]+'</p></div></section>'
    fhtml, fsch = faq_block(c["faqs"])
    h += '<section class="cf-after">'+fhtml+advisory+'<p class="eyebrow">Keep exploring</p><div class="related">'
    for rn,ru in c["related"]:
        h += '<a href="'+ru+'">'+rn+'</a>'
    h += '</div></section></div>'
    graph=[breadcrumb_schema(crumbs_l),article_node(c["h1"],c["desc"],url),fsch]
    page(slug+"/index.html", c["title"], c["desc"], url, _CF_CSS+_CF_EXTRA_CSS+_MX_CSS+h, {"@context":"https://schema.org","@graph":graph})

_RX_SERIES = [("Icon of the Seas from Miami","/cruises/icon-of-the-seas-from-miami/"),("Star of the Seas from Port Canaveral","/cruises/star-of-the-seas-from-port-canaveral/"),("Thrill Island and Surfside guide","/cruises/royal-caribbean-thrill-island-surfside-guide/"),("Perfect Day at CocoCay guide","/cruises/perfect-day-at-cococay-guide/"),("Utopia of the Seas from Port Canaveral","/cruises/utopia-of-the-seas-from-port-canaveral/"),("Utopia of the Seas restaurants and bars","/cruises/utopia-of-the-seas-restaurants-and-bars/"),("Royal Caribbean Alaska cruises 2027","/cruises/royal-caribbean-alaska-cruises-2027/")]
def _rrel(slug, extra):
    me = "/"+slug+"/"
    return [x for x in _RX_SERIES if x[1] != me][:5] + extra[:3]
_RX_EXTRA = [("MSC World America from Miami","/cruises/msc-world-america-from-miami/"),("Cruises from Miami","/cruises/cruises-from-miami/"),("Port Canaveral vs Miami","/cruises/port-canaveral-vs-miami/"),("Family cruise packing list","/essentials/family-cruise-packing-list/")]

# =====================================================================
# 1. Icon of the Seas from Miami
# =====================================================================
_ic_body = (
 '<h2>Icon of the Seas: the short version</h2>'
 '<p class="big">Icon of the Seas is a floating resort with eight neighborhoods, seven pools and the biggest water park at sea, and it sails seven-night Caribbean cruises from Miami.</p>'
 '<p>The ship launched in January 2024 and was the first of Royal Caribbean\'s Icon class. It holds about 5,610 guests at two per cabin and up to 7,600 when every berth is full, with around 2,350 crew. Every regular itinerary ends with a day at Perfect Day at CocoCay, Royal Caribbean\'s private island in the Bahamas.</p>'
 + rf("ic-aft","Icon of the Seas seen from behind with water slides and decks above the stern","Icon of the Seas from the stern.")
 + mfacts([("250,000","gross tons, about"),("1,198 ft","long"),("8","neighborhoods")])
 + '<h2>Eight neighborhoods, one ship</h2>'
 '<p>Instead of one long deck plan, the ship is split into areas with their own mood. Royal Promenade is the indoor main street. Central Park is a garden with restaurants. The AquaDome has a big glass dome with a show at night. Surfside is for families with little kids. Chill Island is the pool area. The Hideaway is a hangout with a suspended infinity pool. Thrill Island is the water park and adventure deck. The Suite Neighborhood is for suite guests.</p>'
 + rf("ic-night-aerial","Icon of the Seas at dusk with the glass AquaDome lounge lit up","Icon of the Seas at dusk.")
 + '<h2>Seven pools, one of them huge</h2>'
 '<p>Chill Island has four pools and is described as the largest pool area at sea. It includes an adults-only pool, an infinity pool and a swim-up bar called Swim &amp; Tonic. The Hideaway has the first suspended infinity pool at sea. Surfside has a splash area for little ones, and Thrill Island has the slides.</p>'
 + rduo(("ic-surfside-pool","A family sitting on the edge of the Surfside water play area on Icon of the Seas","A family cooling off in Surfside."),("ic-decks-aerial","Aerial view of the colorful top decks and pools of Icon of the Seas","The top decks from above."))
 + '<h2>Thrill Island: slides, ropes course, surf and mini golf</h2>'
 '<p>This is the headline attraction. <strong>Category 6</strong> is a water park with an open free-fall drop slide (the tallest drop slide at sea), raft slides that fit four, and two mat-racing slides. <strong>Crown\'s Edge</strong> is a ropes course built around a giant crown-and-anchor, with a swing out over the ocean. There is also a <strong>FlowRider</strong> surf simulator, <strong>Lost Dunes</strong> mini golf, the <strong>Adrenaline Peak</strong> rock wall and a sports court. Some of these attractions carry an extra fee, so ask me what is included on your sailing date.</p>'
 + rtrio(("ic-flowrider","A girl riding the FlowRider surf simulator on Icon of the Seas","FlowRider."),("ic-lost-dunes","The Lost Dunes mini golf course with a slide tower behind it","Lost Dunes mini golf."),("ic-shipwreck-shake","A giant milkshake held up in front of the Surfside atrium","A Desserted milkshake."))
 + mtip("Read more","We built a whole guide to the slides, the ropes course and the kid zone: <a href=\"/cruises/royal-caribbean-thrill-island-surfside-guide/\">Thrill Island and Surfside guide</a>.")
 + '<h2>Surfside: the kid zone</h2>'
 '<p>Surfside is a neighborhood just for families with young children, up to about age six on Icon. It has a splash area, family dining such as Surfside Eatery, and Surfside Family View cabins that look out over it. The Adventure Ocean kids club is on Deck 6, reached by stairs from Surfside.</p>'
 + rf("ic-surfside-atrium","The colorful Surfside neighborhood atrium with umbrellas and balconies on Icon of the Seas","Surfside, the family neighborhood.")
 + '<h2>Eating on board</h2>'
 '<p>The main dining room, the buffet and several restaurants are included in the fare. Specialty restaurants such as Giovanni\'s Table, Playmakers and Starbucks cost extra, and so do sodas, alcohol and the spa. Desserted, the milkshake spot on Thrill Island, sells shakes with and without alcohol.</p>'
 + rf("ic-giovannis","A hand twirling pasta with a glass of red wine at Giovanni's on Icon of the Seas","Pasta and wine at Giovanni's.")
 + '<h2>Cabins and suites</h2>'
 '<p>There are 2,805 cabins in 28 categories. For families, look at the Surfside Family Suites and the Infinite Grand Suite, which both sleep four. The Ultimate Family Townhouse is the splurge: about 1,772 square feet, sleeps up to eight, and has an in-suite slide.</p>'
 + rf("ic-grand-suite","The Infinite Grand Suite bedroom with a sea view on Icon of the Seas","An Infinite Grand Suite.")
 + '<h2>Where Icon of the Seas sails</h2>'
 '<p>Icon sails from Miami every Saturday. A Western Caribbean week visits Costa Maya and Cozumel in Mexico and Roatan in Honduras, then ends at Perfect Day at CocoCay. Eastern Caribbean weeks have included St. Thomas and St. Maarten or St. Kitts. The ship is scheduled to move to Galveston, Texas, from August 2027, so if you want Icon from Miami, book a sailing before then.</p>'
 + rf("ic-st-cococay","Icon of the Seas and Star of the Seas docked together at Perfect Day at CocoCay","Icon of the Seas and her sister ship Star of the Seas at Perfect Day at CocoCay.")
 + '<h2>How much does an Icon of the Seas cruise cost?</h2>'
 '<p>For the Western Caribbean week leaving Miami on December 12, 2026, Gangwaze lists starting fares of about <strong>$1,622</strong> per person for an inside cabin, $2,275 for a balcony and $2,573 for a suite. No ocean-view cabins were offered on that date. Fares move a lot by season, and Christmas and spring break weeks cost more. These are "from" fares for two sharing a cabin.</p>'
 '<table class="cf-zones"><tr><th>Cabin</th><th>Fare from</th><th>Note</th></tr>'
 '<tr><td>Inside</td><td>About $1,622</td><td>December 12, 2026 sailing.</td></tr>'
 '<tr><td>Balcony</td><td>About $2,275</td><td>Same sailing.</td></tr>'
 '<tr><td>Suite</td><td>About $2,573</td><td>Same sailing.</td></tr></table>'
 '<p>Budget extra for gratuities, drinks, Wi-Fi, specialty dining and some Thrill Island attractions.</p>'
 '<h2>Who should book Icon of the Seas</h2>'
 '<p>Pick Icon if you want one ship that keeps kids, teens and adults busy all week, and you are happy in a big crowd. Skip it if you want a quiet, small ship. Tell me your dates and who is going, and I will compare it with Star of the Seas and other Miami sailings.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/icon-of-the-seas-from-miami", crumb="Icon of the Seas from Miami",
 title="Icon of the Seas Cruise From Miami: Itinerary, Cost, Tips | Wonderlocity",
 desc="Icon of the Seas cruise from Miami: 7-night Caribbean routes, Perfect Day at CocoCay, Category 6 water park, Surfside, cabins and fares from about $1,622.",
 hero="ic-ship", hero_pos="50% 55%", hero_pos_m="50% 50%",
 kicker="Royal Caribbean &middot; Miami, Florida", h1="Icon of the Seas from Miami",
 short="Icon of the Seas",
 stats=[("250,000","gross tons, about"),("1,198 ft","long"),("5,610+","guests"),("8","neighborhoods")],
 lede="One ship with the biggest water park at sea, a kids' neighborhood and a private-island beach day. Here is what a week on Icon of the Seas looks like, and what it costs.",
 pills=['Fares <b>from about $1,622</b> per person','<b>7 nights</b> every Saturday','Perfect Day at CocoCay'],
 scores=[("Family fun",5,"Water park, ropes course, surf simulator, mini golf"),("Kids clubs",4,"Adventure Ocean plus the Surfside play area"),("Dining variety",4,"Included venues, plus extra-fee specialty spots"),("Pools &amp; beach vibe",5,"Seven pools and a private island day"),("Teens &amp; thrill seekers",5,"Category 6, Crown's Edge, FlowRider, Adrenaline Peak"),("Quiet time",3,"Adults-only pool and the Hideaway help")],
 body_html=_ic_body,
 price="$1,622", price_note="Inside cabin, double occupancy, December 12, 2026 sailing. Balcony about $2,275 and suites about $2,573 on that date.",
 side=[("Ship","Icon of the Seas"),("Homeport","Miami (until mid-2027)"),("Length","7 nights"),("Goes to","Eastern or Western Caribbean"),("Private island","Perfect Day at CocoCay")],
 alt_h="Planning around Miami?", alt_p="I can plan flights, a pre-cruise hotel and the cruise together.",
 jump="See itineraries", itin_h="Icon of the Seas itineraries from Miami", itin_sub="Seven-night routes that leave on Saturdays. Ports change by week, so ask me for the exact dates you want.",
 cards=[("7","nights","ic-aft","Western Caribbean",["Costa Maya","Roatan","Cozumel","Perfect Day at CocoCay"],"Mexico, Honduras and a beach day at Royal Caribbean's private island.","Example sailing: December 12, 2026"),
        ("7","nights","ic-decks-aerial","Eastern Caribbean",["St. Thomas","St. Maarten or St. Kitts","Perfect Day at CocoCay"],"Island-hopping in the Eastern Caribbean, ending with a beach day.","Ports vary by sailing, ask for your date"),
        ("7","nights","ic-night-aerial","Holiday weeks",["Eastern or Western","Perfect Day at CocoCay"],"Holiday sailings are listed for December 19 and December 26, 2026, with Eastern and Western routes.","Fares are higher at Christmas and New Year")],
 mosaic=[("ic-cat6-aerial","w2","Category 6 water park on Icon of the Seas"),("ic-crowns-edge","h2","Crown's Edge ropes course with the giant anchor logo"),("ic-adrenaline-peak","","A girl climbing the Adrenaline Peak rock wall"),("ic-thrill-surfside","w2","Colorful slides above Surfside"),("ic-evening-aerial","","Icon of the Seas at sea from above"),
         ("ic-surfside-pool","w2","A family in the Surfside water area"),("ic-lost-dunes","h2","Lost Dunes mini golf"),("ic-flowrider","","The FlowRider surf simulator"),("ic-grand-suite","w2","An Infinite Grand Suite"),("ic-giovannis","","Pasta and wine at Giovanni's")],
 credit=_RX_CREDIT,
 faqs=[("Where does Icon of the Seas sail from?","Icon of the Seas is based at PortMiami in Miami, Florida, and sails seven-night Eastern and Western Caribbean cruises. Royal Caribbean has scheduled it to move to Galveston, Texas, starting in August 2027."),
  ("How much does an Icon of the Seas cruise cost?","For the December 12, 2026 sailing from Miami, Gangwaze lists starting fares of about $1,622 per person for an inside cabin, $2,275 for a balcony and $2,573 for a suite, for two sharing a cabin. Prices change often, and holiday weeks cost more. Ask for a live quote on your dates."),
  ("Which islands does Icon of the Seas visit?","Western Caribbean weeks visit Costa Maya and Cozumel in Mexico and Roatan in Honduras. Eastern Caribbean weeks have included St. Thomas and St. Maarten or St. Kitts. Every itinerary includes Perfect Day at CocoCay, Royal Caribbean's private island in the Bahamas."),
  ("Is Icon of the Seas good for kids?","Yes for most families. There is a kids' neighborhood called Surfside, an Adventure Ocean kids club, the Category 6 water park and a splash area. Some thrill activities have age and height limits, and a few cost extra."),
  ("What is included in an Icon of the Seas fare?","The main dining room, the buffet, some restaurants, most entertainment, the kids club and basic drinks are included. Sodas, alcohol, specialty restaurants, the spa and select activities cost extra."),
  ("What is the difference between Icon and Star of the Seas?","They are sister ships of nearly the same size and layout. Star has a more saturated, pop-art look, a Back to the Future show instead of The Wizard of Oz, three new food stalls in the AquaDome Market, and a Surfside zone for kids up to about age ten. Star sails from Port Canaveral, and Icon from Miami.")],
 related=_rrel("cruises/icon-of-the-seas-from-miami", _RX_EXTRA)))

# =====================================================================
# 2. Star of the Seas from Port Canaveral
# =====================================================================
_st_body = (
 '<h2>Star of the Seas: the short version</h2>'
 '<p class="big">Star of the Seas is Icon of the Seas\'s sister ship, and she sails from Port Canaveral near Orlando, so it is the easy Royal Caribbean mega-ship for a Disney or Universal trip.</p>'
 '<p>Star entered service in August 2025, with an inaugural three-night sailing from Port Canaveral. She is about the same size as Icon, with 2,805 cabins and room for over 5,600 guests at two per cabin, and she is powered by LNG. Every itinerary includes Perfect Day at CocoCay.</p>'
 + rf("st-crowns-edge","Star of the Seas Crown's Edge ropes course glowing at dusk with the ocean behind","Crown's Edge on Star of the Seas at dusk.")
 + mfacts([("248,663","gross tons"),("1,196 ft","long"),("8","neighborhoods")])
 + '<h2>What is different from Icon of the Seas</h2>'
 '<p>The two ships share the same layout, but Star has a few changes. The look is brighter and more pop-art. The main theater show is <strong>Back to the Future</strong>, where Icon has The Wizard of Oz. The AquaDome Market has three new food stands: Pig Out BBQ, Mai Thai and La Cocinita. Lincoln Park Supper Club replaces Empire Supper Club, and the kids\' zone in Surfside is for children up to about age ten, compared with about six on Icon.</p>'
 + rduo(("st-central-park","A harpist playing in Central Park on Star of the Seas","Central Park, lined with real plants."),("st-pearl","The Pearl sculpture and the Star of the Seas sign on the Royal Promenade","The Pearl on the Royal Promenade."))
 + '<h2>Eight neighborhoods</h2>'
 '<p>Like Icon, Star is divided into Royal Promenade, Central Park, AquaDome, Surfside, Chill Island, The Hideaway, Thrill Island and the Suite Neighborhood. Central Park has about 30,500 real plants. The Pearl is a kinetic sculpture roughly 45 feet tall on the Royal Promenade, and the Suite Neighborhood is the largest suite-only area in the Royal Caribbean fleet.</p>'
 '<h2>Thrill Island</h2>'
 '<p>Category 6 is the water park, and on Star it includes Frightening Bolt, described as the tallest drop slide at sea. Crown\'s Edge is the ropes course that swings guests out over the ocean. You will also find the FlowRider, Lost Dunes mini golf and a sports court. Some activities cost extra.</p>'
 + rduo(("st-crowns-edge2","A guest on the Crown's Edge ropes course high above the ocean on Star of the Seas","Crown's Edge."),("st-lost-dunes","A family playing Lost Dunes mini golf with water slides behind them","Lost Dunes mini golf."))
 + rf("st-flowrider","A man riding the FlowRider surf simulator on Star of the Seas","The FlowRider.")
 + '<h2>Dining, bars and the casino</h2>'
 '<p>There are more than 40 restaurants, bars and lounges, and about ten of them are included in the fare. Specialty restaurants cost extra. For gamblers there is a casino, Casino Royal.</p>'
 + rf("st-casino","Guests laughing at a roulette table in the Casino Royal on Star of the Seas","Casino Royal.")
 + '<h2>Where Star of the Seas sails</h2>'
 '<p>Star sails from Port Canaveral year-round. Royal Caribbean lists a seven-night Eastern Caribbean week with Perfect Day at CocoCay, San Juan and St. Thomas, and a seven-night Western Caribbean week with Cozumel, Roatan, Costa Maya and Perfect Day at CocoCay. Shorter three-night and four-night sailings that include Perfect Day have also been offered, so ask about them if you only have a long weekend.</p>'
 + mtip("Orlando trip?","Port Canaveral is about an hour from Orlando. If you are combining a theme-park week with a cruise, this is the Royal Caribbean mega-ship that makes the logistics easy. See <a href=\"/cruises/port-canaveral-vs-miami/\">Port Canaveral vs Miami</a>.")
 + '<h2>How much does a Star of the Seas cruise cost?</h2>'
 '<p>NerdWallet, reviewing the ship at launch in 2025, put a seven-night inside cabin at around <strong>$1,200</strong> per person and a balcony at around $2,400, with suites reaching $10,000 or more. Prices have moved since then, so treat these as a starting guide, and ask me for a live quote.</p>'
 '<table class="cf-zones"><tr><th>Cabin</th><th>7-night from about</th><th>Note</th></tr>'
 '<tr><td>Inside</td><td>$1,200</td><td>Per person, two sharing.</td></tr>'
 '<tr><td>Balcony</td><td>$2,400</td><td>Per person, two sharing.</td></tr>'
 '<tr><td>Suite</td><td>$10,000+</td><td>The Ultimate Family Townhouse can cost far more.</td></tr></table>'
 '<h2>Who should book Star of the Seas</h2>'
 '<p>Pick Star if you want the same big-ship fun as Icon and you are flying into Orlando, or you want the newer ship with Back to the Future and a kids zone for older children. Tell me your dates and I will price Star against Icon.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/star-of-the-seas-from-port-canaveral", crumb="Star of the Seas from Port Canaveral",
 title="Star of the Seas Cruise From Port Canaveral: Itinerary, Cost | Wonderlocity",
 desc="Star of the Seas cruise from Port Canaveral near Orlando: 7-night Caribbean routes, Perfect Day at CocoCay, Category 6, differences from Icon and fares from about $1,200.",
 hero="ic-st-cococay", hero_pos="50% 55%", hero_pos_m="50% 50%",
 kicker="Royal Caribbean &middot; Port Canaveral, Florida", h1="Star of the Seas from Port Canaveral",
 short="Star of the Seas",
 stats=[("248,663","gross tons"),("1,196 ft","long"),("5,600+","guests"),("8","neighborhoods")],
 lede="Icon's sister ship sails from Port Canaveral, an hour from Orlando. Here is what is new on Star, where she goes and what a week costs.",
 pills=['Fares <b>from about $1,200</b> per person','<b>7 nights</b> from Port Canaveral','Perfect Day at CocoCay'],
 scores=[("Family fun",5,"Water park, ropes course, surf simulator, mini golf"),("Kids clubs",5,"Surfside zone now for kids up to about ten"),("Dining variety",4,"40+ venues, about ten included"),("Pools &amp; beach vibe",5,"Seven pools and a private island day"),("Theme-park trips",5,"Port Canaveral is near Orlando"),("Quiet time",3,"The Hideaway and adults-only areas help")],
 body_html=_st_body,
 price="$1,200", price_note="Inside cabin, double occupancy, about $1,200 at launch in 2025 per NerdWallet. Balcony about $2,400. Ask for today's fare.",
 side=[("Ship","Star of the Seas"),("Homeport","Port Canaveral (Orlando)"),("Length","7 nights"),("Goes to","Eastern or Western Caribbean"),("Private island","Perfect Day at CocoCay")],
 alt_h="Combining Orlando and a cruise?", alt_p="I can plan the park days, the hotel and the cruise as one trip.",
 jump="See itineraries", itin_h="Star of the Seas itineraries from Port Canaveral", itin_sub="Seven-night routes, plus shorter sailings that come and go. Ask me for dates and prices.",
 cards=[("7","nights","st-lost-dunes","Eastern Caribbean",["Perfect Day at CocoCay","San Juan","St. Thomas"],"Puerto Rico and the U.S. Virgin Islands, with an early beach day at CocoCay.","Order of ports as listed by Royal Caribbean, ask for your date"),
        ("7","nights","st-crowns-edge2","Western Caribbean",["Cozumel","Roatan","Costa Maya","Perfect Day at CocoCay"],"Mexico and Honduras, then the private island on the last day.","Order of ports as listed by Royal Caribbean, ask for your date"),
        ("3-4","nights","st-central-park","Short getaways",["Perfect Day at CocoCay"],"Shorter sailings with Perfect Day have been offered. Great if you only have a long weekend.","Availability changes, ask me")],
 mosaic=[("st-central-park","w2","Central Park on Star of the Seas"),("st-crowns-edge","h2","Crown's Edge at dusk on Star of the Seas"),("st-casino","","Casino Royal on Star of the Seas"),("st-crowns-edge2","w2","Crown's Edge ropes course"),("st-pearl","","The Pearl on the Royal Promenade"),
         ("st-lost-dunes","w2","Lost Dunes mini golf"),("st-flowrider","h2","The FlowRider on Star of the Seas"),("ic-st-cococay","","Star and Icon at Perfect Day at CocoCay"),("st-crowns-edge","w2","Crown's Edge in the evening"),("st-central-park","","A harpist in Central Park")],
 credit=_RX_CREDIT,
 faqs=[("Where does Star of the Seas sail from?","Star of the Seas sails from Port Canaveral, Florida, about an hour from Orlando, on Eastern and Western Caribbean itineraries."),
  ("How much does a Star of the Seas cruise cost?","NerdWallet, reviewing the ship at launch in 2025, listed seven-night fares from around $1,200 per person for an inside cabin and around $2,400 for a balcony. Prices change often, so ask for a live quote for your dates."),
  ("Which islands does Star of the Seas visit?","Royal Caribbean lists an Eastern Caribbean week with Perfect Day at CocoCay, San Juan and St. Thomas, and a Western Caribbean week with Cozumel, Roatan, Costa Maya and Perfect Day at CocoCay. Every itinerary includes Perfect Day at CocoCay."),
  ("Is Star of the Seas good for kids?","Yes. The Surfside kids zone is for children up to about age ten, and the ship also has the Category 6 water park, a splash area and Adventure Ocean. Check height and age rules for each activity."),
  ("What is new on Star of the Seas compared with Icon?","Star has a Back to the Future stage show, three new food stalls in the AquaDome Market (Pig Out BBQ, Mai Thai and La Cocinita), Lincoln Park Supper Club, and a Surfside zone for older kids. The size and layout are nearly the same."),
  ("Is Port Canaveral a good port for Orlando visitors?","Yes. It is about an hour from Orlando, which makes it the easy Royal Caribbean mega-ship port to combine with a theme-park trip.")],
 related=_rrel("cruises/star-of-the-seas-from-port-canaveral", _RX_EXTRA)))

# =====================================================================
# 3. Thrill Island and Surfside guide
# =====================================================================
_th_body = (
 '<h2>Royal Caribbean\'s biggest playground</h2>'
 '<p class="big">Icon of the Seas and Star of the Seas share two areas that sell the trip: Thrill Island for slides and adventure, and Surfside for families with younger kids.</p>'
 '<p>This guide shows what is in each one, who it fits and what to ask before you book. Facts come from published reviews and Royal Caribbean material, and some activities carry extra fees, so confirm the details for your sailing.</p>'
 + rf("ic-cat6-aerial","Aerial view of the Category 6 water park slides on Icon of the Seas","Category 6, the water park on Thrill Island.")
 + '<h2>Category 6: the water park</h2>'
 '<p>Category 6 has an open free-fall drop slide, described as the tallest drop slide at sea. Alongside it are raft slides that fit four riders and two mat-racing slides. On Star of the Seas the drop slide is called Frightening Bolt. Plan on height and age limits, and go early in the morning when lines are shortest.</p>'
 + rduo(("ic-thrill-surfside","Colorful water slides curling above Surfside on Icon of the Seas","Slides above Surfside."),("ic-decks-aerial","The pool decks and slides of Icon of the Seas from above","The pool decks from above."))
 + '<h2>Crown\'s Edge: the ropes course over the ocean</h2>'
 '<p>Crown\'s Edge is built around a giant crown-and-anchor logo on the side of the ship. Guests clip into a harness, walk across ropes and beams high above the deck, and there is a swing that dangles you out over the sea. It is one of the things people talk about most after the cruise.</p>'
 + rduo(("ic-crowns-edge","The Crown's Edge ropes course beside the giant crown and anchor on Icon of the Seas","Crown's Edge on Icon of the Seas."),("st-crowns-edge2","A guest high above the ocean on the Crown's Edge ropes course on Star of the Seas","Crown's Edge on Star of the Seas."))
 + '<h2>FlowRider, rock wall and mini golf</h2>'
 '<p>The <strong>FlowRider</strong> is a surf simulator where you ride a sheet of water on a board or a bodyboard. The <strong>Adrenaline Peak</strong> rock wall is for climbers of all levels. <strong>Lost Dunes</strong> is a mini golf course with a desert-island theme, and there is also a sports court. Teens usually spend most of their time on Thrill Island.</p>'
 + rtrio(("ic-flowrider","A girl surfing on the FlowRider on Icon of the Seas","The FlowRider."),("ic-adrenaline-peak","A girl climbing the Adrenaline Peak rock wall high above the deck","Adrenaline Peak."),("ic-lost-dunes","The Lost Dunes mini golf course","Lost Dunes mini golf."))
 + '<h2>Surfside: the neighborhood for little kids</h2>'
 '<p>Surfside is an open-air family neighborhood with a splash area, a carousel, family dining like Surfside Eatery and Surfside Family View cabins that overlook it. Icon\'s Surfside is for kids up to about age six. Star\'s is for kids up to about ten. The Adventure Ocean kids club is on Deck 6, reached by stairs from Surfside.</p>'
 + rduo(("ic-surfside-pool","A family sitting at the edge of the Surfside splash area","Surfside splash area."),("ic-surfside-atrium","The Surfside neighborhood with umbrellas and balconies","The Surfside neighborhood."))
 + '<h2>Desserted: the milkshake break</h2>'
 '<p>Between rides, Desserted on Thrill Island sells milkshakes in alcoholic and non-alcoholic versions. It is a popular stop for kids and a fun photo.</p>'
 + rf("ic-shipwreck-shake","A giant milkshake held over the Surfside atrium on Icon of the Seas","A milkshake from Desserted.")
 + mtip("What to ask your advisor","Which activities are included on my sailing and which cost extra. Height and age limits for each ride. Whether to choose a Surfside Family View cabin or a regular balcony. I can answer all of these when I price your trip.")
 + '<h2>Which ship: Icon or Star?</h2>'
 '<p>They have almost the same Thrill Island and Surfside. Icon sails from Miami, Star from Port Canaveral. Star\'s Surfside zone suits kids up to about ten, so it may fit slightly older children better. Read the full ship guides: <a href="/cruises/icon-of-the-seas-from-miami/">Icon of the Seas from Miami</a> and <a href="/cruises/star-of-the-seas-from-port-canaveral/">Star of the Seas from Port Canaveral</a>.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/royal-caribbean-thrill-island-surfside-guide", crumb="Thrill Island and Surfside guide",
 title="Royal Caribbean Thrill Island and Surfside Guide | Wonderlocity",
 desc="Royal Caribbean's Thrill Island and Surfside on Icon and Star of the Seas: Category 6 water park, Crown's Edge ropes course, FlowRider, mini golf and the kids zone.",
 hero="ic-cat6-aerial", hero_pos="50% 50%", hero_pos_m="50% 50%",
 kicker="Royal Caribbean &middot; Icon &amp; Star of the Seas", h1="Thrill Island and Surfside guide",
 short="Thrill Island and Surfside",
 stats=[("Tallest","drop slide at sea"),("Crown's Edge","ropes course"),("FlowRider","surf simulator"),("Surfside","kids zone")],
 lede="The slides, the ropes course and the kid zone that make Icon and Star of the Seas famous. What each one is, who it suits and what to ask before you book.",
 pills=['<b>Category 6</b> water park','<b>Crown\'s Edge</b> ropes course','<b>Surfside</b> kids zone'],
 body_html=_th_body,
 price="$1,622", price_label="Icon of the Seas from",
 price_note="Inside cabin, December 12, 2026 sailing from Miami. Star of the Seas fares from about $1,200 at launch (2025).",
 side=[("Ships","Icon and Star of the Seas"),("Ports","Miami and Port Canaveral"),("Length","7 nights"),("Water park","Category 6"),("Kids zone","Surfside")],
 alt_h="Traveling with kids?", alt_p="Tell me their ages and I will pick the cabin and ship that fit best.",
 jump="See itineraries",
 mosaic=[("ic-cat6-aerial","w2","Category 6 water park"),("ic-crowns-edge","h2","Crown's Edge ropes course"),("ic-flowrider","","FlowRider surf simulator"),("st-crowns-edge2","w2","Crown's Edge on Star of the Seas"),("ic-adrenaline-peak","","Adrenaline Peak rock wall"),
         ("ic-surfside-pool","w2","Surfside splash area"),("st-lost-dunes","h2","Lost Dunes mini golf"),("ic-shipwreck-shake","","A milkshake from Desserted"),("ic-thrill-surfside","w2","Slides above Surfside"),("st-flowrider","","FlowRider on Star of the Seas")],
 credit=_RX_CREDIT,
 faqs=[("What is Thrill Island?","Thrill Island is the adventure deck on Icon and Star of the Seas. It has the Category 6 water park, the Crown's Edge ropes course, the FlowRider surf simulator, Lost Dunes mini golf, the Adrenaline Peak rock wall and a sports court."),
  ("What is Surfside?","Surfside is a family neighborhood for young children, with a splash area, family dining and family cabins. On Icon of the Seas it is aimed at kids up to about age six, and on Star of the Seas up to about age ten."),
  ("Are the water slides free?","Reviews say some Thrill Island attractions cost extra. What is included can change by sailing, so ask your advisor to confirm for your date."),
  ("What is Crown's Edge?","Crown's Edge is a ropes course built around a giant crown-and-anchor on the side of the ship, with a swing that takes guests out over the ocean."),
  ("Which ship has the water park, Icon or Star?","Both. They are sister ships with the same Category 6 water park, Crown's Edge and FlowRider. Icon sails from Miami and Star from Port Canaveral.")],
 related=_rrel("cruises/royal-caribbean-thrill-island-surfside-guide", _RX_EXTRA)))
