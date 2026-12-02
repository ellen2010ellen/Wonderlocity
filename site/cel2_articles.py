# Celebrity Xcel articles (5). Executed from build.py after cel_articles.py. Uses cf/cduo/_ci from rci/cel helpers, images in img/cel/xc-*.
_IMGD = 'cel'
_XC_SERIES = [("Celebrity Xcel: ship guide","/cruises/celebrity-xcel-ship-guide/"),
 ("Celebrity Xcel: The Bazaar, Mosaic and Spice Cafe","/cruises/celebrity-xcel-bazaar-mosaic-spice-cafe/"),
 ("Celebrity Xcel: Rooftop Garden, Bora and Pool Club","/cruises/celebrity-xcel-rooftop-garden-bora-pool-club/"),
 ("Celebrity Xcel: spa, Solarium and Vitamin D Deck","/cruises/celebrity-xcel-spa-solarium-vitamin-d-deck/"),
 ("Celebrity Xcel from Miami, 2026-2027","/cruises/celebrity-xcel-caribbean-from-miami-2026-2027/")]
def _xrel(slug):
    me = "/"+slug+"/"
    return [x for x in _XC_SERIES if x[1] != me] + [("Celebrity Edge: ship guide","/cruises/celebrity-edge-ship-guide/"),("Celebrity vs Royal Caribbean and Carnival","/cruises/celebrity-vs-royal-caribbean-and-carnival/"),("Cruises from Miami","/cruises/cruises-from-miami/")]
_XC_NOTE = _CX_NOTE
_XC_SHIP = '<a href="/cruises/celebrity-xcel-ship-guide/">Celebrity Xcel</a>'

# ---------------------------------------------------------------- 1. Ship guide
_x1 = (
 '<h2>Celebrity Xcel: the short version</h2>'
 '<p class="big">Celebrity Xcel is the newest and biggest ship in Celebrity\'s Edge Series, built for couples and adult travelers who want design, food and a calmer ship, with Caribbean cruises from Miami and Fort Lauderdale.</p>'
 '<p>Xcel entered service in November 2025 from Fort Lauderdale. She is about 1,073 feet long and about 128 feet wide, with about 141,000 gross tons, 1,646 staterooms and room for about 3,260 guests at double occupancy. That makes her bigger than <a href="/cruises/celebrity-edge-ship-guide/">Celebrity Edge</a> (1,004 feet, about 2,900 guests) but still smaller than the mega ships of Royal Caribbean.</p>'
 + cf("xc-exterior3","Aerial view of Celebrity Xcel at sea at sunset with the orange Magic Carpet platform","Celebrity Xcel at sunset.")
 + '<h2>Ship facts</h2>'
 '<table class="cf-zones"><tr><th>Fact</th><th>Celebrity Xcel</th></tr>'
 '<tr><td>Entered service</td><td>November 2025</td></tr>'
 '<tr><td>Length</td><td>About 1,073 ft</td></tr>'
 '<tr><td>Width (beam)</td><td>About 128 ft</td></tr>'
 '<tr><td>Gross tonnage</td><td>About 141,000</td></tr>'
 '<tr><td>Guests (double occupancy)</td><td>About 3,260</td></tr>'
 '<tr><td>Staterooms</td><td>1,646</td></tr>'
 '<tr><td>Crew</td><td>About 1,400</td></tr>'
 '<tr><td>Homeports 2026-2027</td><td>Miami, Fort Lauderdale, Barcelona, Athens (Piraeus)</td></tr></table>'
 + mtip("About the numbers","Length and tonnage come from Celebrity and cruise-industry guides. Width comes from a deck-plan site. Guest counts vary by source, from about 3,260 to 3,950 at full capacity.")
 + '<h2>What is new on Xcel</h2>'
 '<p>Xcel keeps the Edge Series look, including the orange <strong>Magic Carpet</strong> platform, and adds seven new spaces. <strong>The Bazaar</strong> is a three-deck space that replaces the Eden of the earlier ships. <strong>Bora</strong> is a Mediterranean rooftop restaurant. The <strong>Pool Club</strong> was redesigned with a pool valet and cabanas. The spa is Celebrity\'s largest, and the ship also has a first Celebrity Flagship store. Read our guides to each: <a href="/cruises/celebrity-xcel-bazaar-mosaic-spice-cafe/">The Bazaar</a>, <a href="/cruises/celebrity-xcel-rooftop-garden-bora-pool-club/">Rooftop Garden, Bora and Pool Club</a> and <a href="/cruises/celebrity-xcel-spa-solarium-vitamin-d-deck/">the spa and Solarium</a>.</p>'
 + cduo(("xc-flagship","The Celebrity Flagship store on Celebrity Xcel with blue seating and an orange X logo","The Celebrity Flagship store."),("xc-tunnel","A tunnel of colorful LED screens with tropical leaves on Celebrity Xcel","The Tunnel in The Bazaar."))
 + '<h2>Cabins</h2>'
 '<p>At launch Celebrity listed 198 suites, 163 AquaClass staterooms, 299 Concierge Class staterooms, 664 veranda and Infinite Veranda staterooms, 153 ocean view and 169 inside. Suite guests get extra perks, and AquaClass guests have access to the Blu restaurant. An Infinite Veranda is a glass-enclosed porch that opens at the top, which gives you more floor space than a regular balcony.</p>'
 '<h2>Is Xcel good for kids?</h2>'
 '<p>Xcel is built mainly for adults. Celebrity has <strong>Camp at Sea</strong> for children under 18, with a digital game wall of more than 50 games, but there are fewer kids on board and fewer attractions than on Royal Caribbean or Carnival. Families who want slides and a big kids\' zone often prefer <a href="/cruises/icon-of-the-seas-from-miami/">Icon of the Seas</a>. Couples, friends and multi-generation groups with older kids fit Xcel better.</p>'
 '<h2>Entertainment and nightlife</h2>'
 '<p>Xcel has more than 75 resident performers, three theater productions and two interactive shows in The Club. The Attic is an adults-only lounge with retro games open around the clock. There is also a hidden speakeasy called IYKYK and a Saddle Up Saloon country dance party.</p>'
 '<h2>Where Xcel sails</h2>'
 '<p>From November 2026 to April 2027 Xcel sails seven-night Caribbean cruises from Miami. In summer 2027 she goes to Europe, from Barcelona and Athens, and returns to Florida in the fall. See <a href="/cruises/celebrity-xcel-caribbean-from-miami-2026-2027/">Celebrity Xcel from Miami, 2026-2027</a> for routes and fares.</p>'
 + _XC_NOTE)
rx_page(dict(
 slug="cruises/celebrity-xcel-ship-guide", crumb="Celebrity Xcel ship guide",
 title="Celebrity Xcel Ship Guide: Size, Cabins, Kids, Where She Sails | Wonderlocity",
 desc="Celebrity Xcel ship guide: length, width, guests, cabins, what is new on board, who the ship suits and where she sails, with Caribbean cruises from Miami in 2026-2027.",
 hero="xc-exterior3", hero_pos="50% 55%", hero_pos_m="55% 55%",
 kicker="Celebrity Cruises &middot; Edge Series", h1="Celebrity Xcel: ship guide",
 short="Celebrity Xcel",
 stats=[("1,073 ft","length"),("About 3,260","guests"),("1,646","staterooms"),("From $978","7 nights, Miami")],
 lede="The newest ship in Celebrity's Edge Series, built for couples and adult travelers. Here is the size, the cabins, what is new and who she suits.",
 pills=['Fares <b>from about $978</b>','<b>The Bazaar</b> and Bora','Miami and Fort Lauderdale'],
 scores=[("Food &amp; drink",5,"Mosaic, Bora, Spice Cafe, bars"),("Design &amp; calm",5,"Modern, adult-leaning ship"),("Couples &amp; friends",5,"Built around adult travelers"),("Families with kids",3,"Camp at Sea, but fewer kid attractions"),("Nightlife",4,"Attic, speakeasy, saloon, shows"),("Value",3,"Fares above mainstream lines")],
 body_html=_x1,
 price="$978", price_label="Caribbean cruises on Xcel from",
 price_note="Seven-night Bahamas, Mexico and Cayman sailing from Miami, taxes and fees included, as listed by Cruiseweb. Fares change, ask for today's price.",
 side=[("Ship","Celebrity Xcel"),("Entered service","November 2025"),("Length x width","About 1,073 ft x 128 ft"),("Guests","About 3,260 (double)"),("Staterooms","1,646"),("Best for","Couples, friends, adults")],
 alt_h="Is Xcel the right ship?", alt_p="Tell me who is traveling and your budget and I will compare Xcel with other ships.",
 jump="See sailings", itin_h="Celebrity Xcel sailings", itin_sub="Winter Caribbean from Miami, summer Europe. Ask me for dates and prices.",
 cards=[("7","nights","xc-caribbean","Bahamas, Mexico and Cayman",["Nassau","Cozumel","Grand Cayman"],"Miami round trip, from about $978 per person. Several sailings from December 2026 to March 2027.","Check live dates and ports"),
        ("7","nights","xc-exterior4","St. Thomas and Antigua",["Nassau","St. Thomas","Antigua"],"Miami round trip, from about $1,004 per person, December 2026 to March 2027.","Check live dates and ports")],
 mosaic=[("xc-exterior3","w2","Celebrity Xcel at sunset"),("xc-bazaar-carnival","h2","The Bazaar"),("xc-pool-club","","The Pool Club"),("xc-rooftop","w2","The Rooftop Garden"),("xc-bora","","Bora"),
         ("xc-hydra","w2","The Hydra Room in the spa"),("xc-mosaic","h2","Mosaic"),("xc-solarium","","The Solarium"),("xc-caribbean","w2","Xcel in the Caribbean"),("xc-market2","","The Market at the Bazaar")],
 credit=_CX_CREDIT,
 faqs=[("How big is Celebrity Xcel?","Celebrity Xcel is about 1,073 feet long and about 128 feet wide, with about 141,000 gross tons and 1,646 staterooms."),
  ("How many guests does Celebrity Xcel carry?","About 3,260 at double occupancy. Maximum capacity is higher, and sources list up to about 3,950."),
  ("Is Celebrity Xcel good for kids?","Xcel is built mainly for adults. Celebrity has Camp at Sea for children under 18, but there are fewer kids and fewer attractions than on Royal Caribbean or Carnival."),
  ("Where does Celebrity Xcel sail?","Seven-night Caribbean cruises from Miami from November 2026 to April 2027, Europe from Barcelona and Athens in summer 2027, and Fort Lauderdale again from November 2027."),
  ("How much does a Celebrity Xcel cruise cost?","Cruiseweb lists seven-night Caribbean sailings from Miami starting around $978 to $1,125 per person with taxes and fees. Prices vary by date and cabin."),
  ("What is The Bazaar?","The Bazaar is a three-deck space on Xcel with dining, shops, activities and rotating destination festivals. It replaces Eden from the earlier Edge ships.")],
 related=_xrel("cruises/celebrity-xcel-ship-guide")))

# ---------------------------------------------------------------- 2. Bazaar
_x2 = (
 '<h2>The Bazaar: the short version</h2>'
 '<p class="big">The Bazaar is a three-deck space in the middle of Celebrity Xcel with restaurants, shops, activities and festivals that change the look of the room through the day.</p>'
 '<p>It is the signature space of the ship and replaces Eden from <a href="/cruises/celebrity-edge-ship-guide/">Celebrity Edge</a>. Celebrity says it rotates through four destination-inspired festivals: Aqua, Viva, Flora and Carnival. It also has shops with local artisan goods, cooking and dance classes and pop-up entertainment.</p>'
 + cf("xc-bazaar-carnival","The Bazaar on Celebrity Xcel during the Carnival festival with colorful LED arches and a bar","The Bazaar during the Carnival festival.")
 + '<h2>Mosaic</h2>'
 '<p>Mosaic is a fine-dining restaurant with an open kitchen inside The Bazaar. It replaces Eden as the ship\'s specialty restaurant with sea views. Ask me whether a cover charge applies on your sailing, since specialty venues on Celebrity usually cost extra.</p>'
 + cduo(("xc-mosaic-room","The Mosaic restaurant on Celebrity Xcel with sea views through a glass wall and colorful LED arches","The Mosaic dining room."),("xc-chefs-table","A Mosaic dining counter with a chef's table setting and warm lighting on Celebrity Xcel","A counter table at Mosaic."))
 + cf("xc-mosaic","The open kitchen and a dining area at Mosaic on Celebrity Xcel","The open kitchen at Mosaic.")
 + '<h2>Spice Cafe</h2>'
 '<p>Spice Cafe is a casual spot for breakfast and lunch in The Bazaar, with grab-and-go food, coffee and seating, plus a terrace with sea views. It is the easy choice when you do not want a sit-down meal.</p>'
 + cduo(("xc-spice","The Spice Cafe grab-and-go counter with green tiles and patterned floor on Celebrity Xcel","Spice Cafe."),("xc-spice-terrace","The Spice Cafe terrace with tables beside floor-to-ceiling windows on Celebrity Xcel","The Spice Cafe terrace."))
 + '<h2>The Market and shopping</h2>'
 '<p>The Market at the Bazaar sells local and cultural items, such as bags, clothes and food gifts. Next to it is the <strong>Celebrity Flagship</strong>, Celebrity\'s first Flagship store. It is also an interactive exhibit with trivia, historical items and engraved or embroidered souvenirs.</p>'
 + cduo(("xc-market2","Bags and gifts on display at The Market at the Bazaar on Celebrity Xcel","The Market."),("xc-market3","A shop with orange shelves and a pink flower arrangement in The Market at the Bazaar","Inside The Market."),tall=False)
 + cf("xc-flagship-model","A ship model and display cases in the Celebrity Flagship store on Celebrity Xcel","The Celebrity Flagship store.")
 + '<h2>The Tunnel and festivals</h2>'
 '<p>The Tunnel is a walkway lined with LED screens that match the festival of the day. It is one of the most photographed spots on the ship.</p>'
 + cf("xc-tunnel","A tunnel of colorful LED screens with tropical leaves on Celebrity Xcel","The Tunnel in The Bazaar.")
 + '<h2>Who will like The Bazaar</h2>'
 '<p>Couples and friends who like good food, design and a lively but not loud evening. Families can use Spice Cafe, but The Bazaar is built around adults. See the <a href="/cruises/celebrity-xcel-ship-guide/">Celebrity Xcel ship guide</a> for kids and cabins.</p>'
 + _XC_NOTE)
rx_page(dict(
 slug="cruises/celebrity-xcel-bazaar-mosaic-spice-cafe", crumb="Celebrity Xcel: The Bazaar, Mosaic and Spice Cafe",
 title="Celebrity Xcel The Bazaar: Mosaic, Spice Cafe, Market and Festivals | Wonderlocity",
 desc="Celebrity Xcel's Bazaar explained: the Mosaic restaurant, Spice Cafe, The Market, the Flagship store, the Tunnel and the four rotating festivals.",
 hero="xc-bazaar-carnival", hero_pos="50% 40%", hero_pos_m="50% 40%",
 kicker="Celebrity Cruises &middot; Xcel dining and shops", h1="Celebrity Xcel: The Bazaar, Mosaic and Spice Cafe",
 short="The Bazaar",
 stats=[("3 decks","The Bazaar"),("4","festivals"),("Mosaic","fine dining"),("Spice Cafe","casual")],
 lede="The signature space on Celebrity's newest ship. Here is what is in The Bazaar, where to eat and what the festivals are.",
 pills=['<b>Mosaic</b> open kitchen','<b>Spice Cafe</b> grab and go','<b>The Market</b> and Flagship store'],
 body_html=_x2,
 price="$978", price_label="Xcel cruises from",
 price_note="Seven-night Bahamas, Mexico and Cayman sailing from Miami, taxes and fees included, as listed by Cruiseweb.",
 side=[("Space","The Bazaar, three decks"),("Restaurants","Mosaic, Spice Cafe"),("Shops","The Market, Flagship store"),("Festivals","Aqua, Viva, Flora, Carnival"),("Replaces","Eden on Edge ships")],
 alt_h="Planning dinners on Xcel?", alt_p="I can tell you which venues to prebook for your sailing.",
 jump="Get priced",
 mosaic=[("xc-bazaar-carnival","w2","The Bazaar, Carnival festival"),("xc-mosaic-room","h2","The Mosaic dining room"),("xc-spice","","Spice Cafe"),("xc-market3","w2","The Market"),("xc-tunnel","","The Tunnel"),
         ("xc-spice-terrace","w2","The Spice Cafe terrace"),("xc-flagship","h2","The Celebrity Flagship store"),("xc-market2","","Gifts at The Market"),("xc-chefs-table","w2","A counter table at Mosaic"),("xc-bazaar-carnival2","","A bar in The Bazaar")],
 credit=_CX_CREDIT,
 faqs=[("What is The Bazaar on Celebrity Xcel?","The Bazaar is a three-deck space with restaurants, shops, activities and four rotating festivals called Aqua, Viva, Flora and Carnival."),
  ("What is Mosaic on Celebrity Xcel?","Mosaic is a fine-dining restaurant with an open kitchen in The Bazaar. It replaces Eden from the earlier Edge Series ships."),
  ("What is Spice Cafe?","Spice Cafe is a casual breakfast and lunch spot in The Bazaar with grab-and-go food and a terrace."),
  ("Is Mosaic free?","Celebrity usually charges extra for specialty restaurants. Ask me about the cover price for your sailing."),
  ("What is the Celebrity Flagship store?","It is Celebrity's first Flagship store, a retail space and interactive exhibit with trivia, historical items and engraved or embroidered souvenirs."),
  ("What is The Tunnel?","The Tunnel is a walkway in The Bazaar lined with LED screens that change with the festival.")],
 related=_xrel("cruises/celebrity-xcel-bazaar-mosaic-spice-cafe")))

# ---------------------------------------------------------------- 3. Rooftop, Bora, Pool Club
_x3 = (
 '<h2>The top decks of Celebrity Xcel: the short version</h2>'
 '<p class="big">The top of the ship is where Xcel is at its most relaxed, with a garden lawn, a Mediterranean restaurant called Bora and a redesigned Pool Club with a pool valet.</p>'
 + cf("xc-rooftop","The Rooftop Garden on Celebrity Xcel with plants, an arch of flowers and the large X sign","The Rooftop Garden.")
 + '<h2>Rooftop Garden</h2>'
 '<p>The Rooftop Garden is an outdoor space with planters, lounging and seating, under the big blue X sign of the ship. On sea days it is a quiet place to sit away from the pool. The earlier Edge ships have a similar garden with a grill, and on Xcel the grill restaurant has been replaced by Bora.</p>'
 + cduo(("xc-rooftop2","A flower-covered arch and outdoor seating in the Rooftop Garden on Celebrity Xcel","Flowers in the garden."),("xc-bora","The Bora restaurant on Celebrity Xcel with a tree of yellow flowers and ocean views","Bora at the top of the ship."))
 + '<h2>Bora</h2>'
 '<p>Bora is an outdoor-style restaurant at the top of the ship with Mediterranean-inspired dishes. It serves brunch, with a Bloody Mary bar, and a quieter dinner with Greek and Italian music. Check whether a cover charge applies on your sailing.</p>'
 + '<h2>The Pool Club</h2>'
 '<p>The Pool Club has more shade and new seating than on earlier ships. A pool valet brings chilled towels, card games and sunscreen and holds your things. Private cabanas come with dedicated service. On the last sea day of Caribbean cruises Celebrity runs the \"Poolest Day Ever\" event with live music, games and drinks, followed by a \"Shine the Night\" poolside party at sunset.</p>'
 + cf("xc-pool-club","The Celebrity Pool Club on Xcel with lounge chairs, a pool and a large screen","The Pool Club.")
 + cf("xc-cabanas","Private cabanas at the Celebrity Pool Club with orange umbrellas and loungers","Cabanas at the Pool Club.")
 + mtip("Cabanas","Cabanas are an extra-cost option. I can ask for current prices for your sailing.")
 + '<h2>Tips for the top decks</h2>'
 '<table class="cf-zones"><tr><th>Tip</th><th>Why</th></tr>'
 '<tr><td>Go early on sea days</td><td>Shaded seats go first.</td></tr>'
 '<tr><td>Try Bora for brunch</td><td>The Bloody Mary bar and a lighter pace.</td></tr>'
 '<tr><td>Ask about cabanas</td><td>They can sell out on warm itineraries.</td></tr>'
 '<tr><td>Bring sun gear</td><td>Sunscreen, hat and sunglasses.</td></tr></table>'
 '<p>See the full <a href="/cruises/celebrity-xcel-ship-guide/">Celebrity Xcel ship guide</a> and the <a href="/cruises/celebrity-xcel-spa-solarium-vitamin-d-deck/">spa and Solarium guide</a>.</p>'
 + _XC_NOTE)
rx_page(dict(
 slug="cruises/celebrity-xcel-rooftop-garden-bora-pool-club", crumb="Celebrity Xcel: Rooftop Garden, Bora and Pool Club",
 title="Celebrity Xcel Rooftop Garden, Bora and Pool Club: Cabanas and Brunch | Wonderlocity",
 desc="Celebrity Xcel top decks explained: the Rooftop Garden, Bora Mediterranean restaurant and the Pool Club with pool valet and cabanas.",
 hero="xc-rooftop", hero_pos="50% 50%", hero_pos_m="50% 50%",
 kicker="Celebrity Cruises &middot; Xcel top decks", h1="Celebrity Xcel: Rooftop Garden, Bora and Pool Club",
 short="Xcel top decks",
 stats=[("Bora","Mediterranean"),("Pool valet","chilled towels"),("Cabanas","private"),("Garden","rooftop")],
 lede="Where to relax on Celebrity Xcel: the Rooftop Garden, Bora for brunch and the redesigned Pool Club.",
 pills=['<b>Bora</b> brunch and dinner','<b>Pool Club</b> with valet','Private cabanas'],
 body_html=_x3,
 price="$978", price_label="Xcel cruises from",
 price_note="Seven-night Bahamas, Mexico and Cayman sailing from Miami, taxes and fees included, as listed by Cruiseweb.",
 side=[("Garden","Rooftop Garden, outdoor seating"),("Restaurant","Bora (Mediterranean)"),("Pool","Pool Club, valet, cabanas"),("Event","Poolest Day Ever"),("Best for","Adults and couples")],
 alt_h="Want cabana pricing?", alt_p="I can ask for current prices for your sailing.",
 jump="Get priced",
 mosaic=[("xc-rooftop","w2","The Rooftop Garden"),("xc-pool-club","h2","The Pool Club"),("xc-bora","","Bora"),("xc-cabanas","w2","Cabanas"),("xc-rooftop2","","Flowers in the garden"),
         ("xc-exterior4","w2","Xcel at sea"),("xc-vitamind","h2","The Vitamin D Deck"),("xc-solarium","","The Solarium"),("xc-caribbean","w2","Xcel in the Caribbean"),("xc-hydra","","The Hydra Room")],
 credit=_CX_CREDIT,
 faqs=[("What is Bora on Celebrity Xcel?","Bora is a rooftop-style restaurant with Mediterranean-inspired dishes, brunch with a Bloody Mary bar and a quiet dinner."),
  ("What is the Celebrity Pool Club?","The Pool Club is the pool area on Xcel with shade, new seating, a pool valet and private cabanas."),
  ("What does the pool valet do?","It offers chilled towels, card games and sunscreen, and holds your things."),
  ("Are cabanas free?","No. Cabanas are an extra-cost option. Ask me for current prices."),
  ("What is the Poolest Day Ever?","An event on the last sea day of Caribbean cruises with live music, pool games and drinks."),
  ("Is the Rooftop Garden for kids?","It is a relaxed adult-leaning space. Kids can use it, but Camp at Sea is the kids' program.")],
 related=_xrel("cruises/celebrity-xcel-rooftop-garden-bora-pool-club")))

# ---------------------------------------------------------------- 4. Spa
_x4 = (
 '<h2>Spa and Solarium: the short version</h2>'
 '<p class="big">Celebrity Xcel has the biggest spa in the Celebrity fleet, with more than 120 treatments, the line\'s first Hydra Room and an outdoor Vitamin D Deck.</p>'
 + cf("xc-hydra","The Hydra Room pool in the spa of Celebrity Xcel with a pebble wall and jets","The Hydra Room.")
 + '<h2>Hydra Room</h2>'
 '<p>The Hydra Room is a warm, jetted pool with heated loungers, part of the expanded Thermal Suite. It is the first Hydra Room in Celebrity\'s fleet.</p>'
 '<h2>Vitamin D Deck</h2>'
 '<p>The Vitamin D Deck is an outdoor deck at the front of the ship for Thermal Suite guests, with sunbeds and complimentary non-alcoholic drinks. It is a calm place to lie in the sun away from the pool crowds.</p>'
 + cf("xc-vitamind","Pink sunbeds on the Vitamin D Deck at the front of Celebrity Xcel under white canopy ribs","The Vitamin D Deck.")
 + '<h2>The Solarium</h2>'
 '<p>The Solarium is a glass-roofed area with a pool, lounge chairs and a view of the sea, a bright place to relax on any weather day.</p>'
 + cf("xc-solarium","The glass-roofed Solarium on Celebrity Xcel with a round pool and teal lounge chairs","The Solarium.")
 + '<h2>Other spa features</h2>'
 '<p>The spa has a Skin Lab and a bubbles bar. Treatments and the Thermal Suite cost extra, and prices vary, so ask me before you budget.</p>'
 + mtip("Thermal Suite pass","The Vitamin D Deck is exclusive to Thermal Suite guests, so you need the Thermal Suite pass to use it.")
 + '<h2>Is it worth it?</h2>'
 '<p>If a spa day is part of why you cruise, Xcel is one of the best Celebrity ships for it. If not, the Solarium and the Pool Club give you quiet places for free. Read the <a href="/cruises/celebrity-xcel-ship-guide/">Celebrity Xcel ship guide</a> and the <a href="/cruises/celebrity-xcel-rooftop-garden-bora-pool-club/">top decks guide</a>.</p>'
 + _XC_NOTE)
rx_page(dict(
 slug="cruises/celebrity-xcel-spa-solarium-vitamin-d-deck", crumb="Celebrity Xcel: spa, Solarium and Vitamin D Deck",
 title="Celebrity Xcel Spa: Hydra Room, Vitamin D Deck and Solarium | Wonderlocity",
 desc="Celebrity Xcel spa guide: the Hydra Room, the outdoor Vitamin D Deck, the Solarium and more than 120 treatments in the largest spa in the Celebrity fleet.",
 hero="xc-hydra", hero_pos="50% 50%", hero_pos_m="50% 50%",
 kicker="Celebrity Cruises &middot; Xcel wellness", h1="Celebrity Xcel: spa, Solarium and Vitamin D Deck",
 short="Xcel spa",
 stats=[("120+","treatments"),("Hydra Room","first on a Celebrity ship"),("Vitamin D","outdoor deck"),("Largest","Celebrity spa")],
 lede="The biggest spa in the Celebrity fleet. Here is what is in it and what is worth paying for.",
 pills=['<b>Hydra Room</b> warm pool','<b>Vitamin D Deck</b>','<b>Solarium</b>'],
 body_html=_x4,
 price="$978", price_label="Xcel cruises from",
 price_note="Seven-night Bahamas, Mexico and Cayman sailing from Miami, taxes and fees included, as listed by Cruiseweb. Spa services are extra.",
 side=[("Treatments","More than 120"),("Pool","Hydra Room, jetted and warm"),("Outdoor","Vitamin D Deck"),("Also","Skin Lab, bubbles bar"),("Cost","Extra, ask for prices")],
 alt_h="Planning a spa cruise?", alt_p="I can add spa and Thermal Suite passes to your quote.",
 jump="Get priced",
 mosaic=[("xc-hydra","w2","The Hydra Room"),("xc-vitamind","h2","The Vitamin D Deck"),("xc-solarium","","The Solarium"),("xc-pool-club","w2","The Pool Club"),("xc-cabanas","","Cabanas"),
         ("xc-rooftop","w2","The Rooftop Garden"),("xc-bora","h2","Bora"),("xc-exterior3","","Xcel at sunset"),("xc-caribbean","w2","Xcel in the Caribbean"),("xc-rooftop2","","The garden arch")],
 credit=_CX_CREDIT,
 faqs=[("How big is the Celebrity Xcel spa?","It is the largest spa in the Celebrity fleet, with more than 120 treatments."),
  ("What is the Hydra Room?","A warm, jetted pool with heated loungers in the Thermal Suite, the first Hydra Room in Celebrity's fleet."),
  ("What is the Vitamin D Deck?","An outdoor deck at the front of the ship for Thermal Suite guests, with sunbeds and complimentary non-alcoholic drinks."),
  ("Do I need to pay for the Thermal Suite?","Yes, the Thermal Suite and treatments cost extra. Ask me for current prices."),
  ("Is the Solarium free?","The Solarium is a public pool area. Ask me for details for your sailing."),
  ("Is the spa good for couples?","Yes. Xcel is built for adults and couples, and the spa is one of the main reasons to choose her.")],
 related=_xrel("cruises/celebrity-xcel-spa-solarium-vitamin-d-deck")))

# ---------------------------------------------------------------- 5. Caribbean from Miami
_x5 = (
 '<h2>Celebrity Xcel from Miami: the short version</h2>'
 '<p class="big">From November 2026 to April 2027 Celebrity Xcel sails seven-night Caribbean cruises from Miami, with fares starting around $978 per person.</p>'
 '<p>Xcel is based at PortMiami for the winter, which makes it an easy cruise for travelers flying into South Florida. Routes cover the Bahamas, Mexico, the Cayman Islands and the eastern Caribbean. Prices below are the starting fares listed by Cruiseweb, per person, double occupancy, taxes and fees included. They change often.</p>'
 + cf("xc-caribbean","Celebrity Xcel sailing in the Caribbean with green hills behind","Celebrity Xcel in the Caribbean.")
 + '<h2>Routes and fares</h2>'
 '<table class="cf-zones"><tr><th>Route</th><th>Dates</th><th>From</th></tr>'
 '<tr><td>7 nights Bahamas, Mexico and Cayman</td><td>Dec 13, 2026 - Mar 28, 2027</td><td>$978</td></tr>'
 '<tr><td>7 nights St. Thomas and Antigua</td><td>Dec 6, 2026 - Mar 21, 2027</td><td>$1,004</td></tr>'
 '<tr><td>7 nights Tortola and St. Maarten Holiday</td><td>Dec 20, 2026 - Apr 4, 2027</td><td>$1,085</td></tr>'
 '<tr><td>7 nights Puerto Plata and St. Maarten</td><td>Jan 10 - Mar 14, 2027</td><td>$1,125</td></tr></table>'
 '<p>Cruise Critic also lists seven-night Aruba, Bonaire and Curacao sailings, and the current eight-night Aruba, Bonaire and Curacao cruise from Miami in late 2026 started around $1,541 per person.</p>'
 + '<h2>Bahamas, Mexico and Cayman</h2>'
 '<p>This route calls at Nassau, Cozumel and George Town (Grand Cayman), and Bimini on some sailings. It is the best first Xcel cruise, with beaches, shopping and snorkeling and the lowest fares.</p>'
 + cf("xc-exterior4","Aerial view of Celebrity Xcel sailing at sunset","Xcel at sea.")
 + '<h2>St. Thomas and Antigua</h2>'
 '<p>A longer eastern Caribbean route with Nassau, Charlotte Amalie (St. Thomas) and St. John\'s (Antigua). It has more sea time and more island variety.</p>'
 + mtip("Holiday sailings","The Tortola and St. Maarten Holiday cruise leaves on December 20, 2026, and holiday weeks cost more and sell out early. Book soon if you want that week.")
 + '<h2>Fort Lauderdale from November 2027</h2>'
 '<p>Xcel returns to Fort Lauderdale in November 2027. Cruiseweb lists six-night Mexico and Honduras cruises from $904 and seven-night Cayman, Mexico and Bahamas cruises from $934.</p>'
 '<h2>Who should book</h2>'
 '<p>Couples, friends and adult groups who want a calm, well-designed ship in warm water. If you travel with young children, compare Xcel with <a href="/cruises/icon-of-the-seas-from-miami/">Icon of the Seas</a> or <a href="/cruises/carnival-cruise-line-review/">Carnival</a>. Read the <a href="/cruises/celebrity-xcel-ship-guide/">Celebrity Xcel ship guide</a> and the <a href="/cruises/celebrity-vs-royal-caribbean-and-carnival/">line comparison</a>.</p>'
 + _XC_NOTE)
rx_page(dict(
 slug="cruises/celebrity-xcel-caribbean-from-miami-2026-2027", crumb="Celebrity Xcel from Miami, 2026-2027",
 title="Celebrity Xcel From Miami 2026-2027: Caribbean Itineraries and Fares | Wonderlocity",
 desc="Celebrity Xcel Caribbean cruises from Miami, November 2026 to April 2027: Bahamas, Mexico and Cayman, St. Thomas and Antigua, holiday sailings and fares from about $978.",
 hero="xc-caribbean", hero_pos="50% 55%", hero_pos_m="50% 55%",
 kicker="Celebrity Cruises &middot; Miami, Florida", h1="Celebrity Xcel from Miami, 2026-2027",
 short="Celebrity Xcel from Miami",
 stats=[("7","nights"),("Nov-Apr","Miami season"),("Miami","homeport"),("From $978","per person")],
 lede="Seven-night Caribbean cruises on Celebrity's newest ship. Here are the routes, dates and starting fares.",
 pills=['Fares <b>from about $978</b>','<b>Miami</b> round trip','Bahamas, Mexico, Cayman'],
 body_html=_x5,
 price="$978", price_note="Seven-night Bahamas, Mexico and Cayman sailing from Miami, taxes and fees included, as listed by Cruiseweb. Fares change, ask for today's price.",
 side=[("Ship","Celebrity Xcel"),("Homeport","Miami, Nov 2026 - Apr 2027"),("Length","7 nights"),("Routes","Bahamas, Mexico, Cayman, St. Thomas, Antigua"),("Next","Fort Lauderdale from Nov 2027")],
 alt_h="Planning a Caribbean cruise?", alt_p="I can pick the route, cabin and flights for you.",
 jump="See the routes", itin_h="Celebrity Xcel Caribbean routes", itin_sub="Seven-night cruises from Miami. Ask me for dates and prices.",
 cards=[("7","nights","xc-caribbean","Bahamas, Mexico and Cayman",["Nassau","Cozumel","Grand Cayman"],"From about $978 per person, December 2026 to March 2027.","Check live dates and ports"),
        ("7","nights","xc-exterior4","St. Thomas and Antigua",["Nassau","St. Thomas","Antigua"],"From about $1,004 per person, December 2026 to March 2027.","Check live dates and ports"),
        ("7","nights","xc-exterior3","Tortola and St. Maarten Holiday",["Tortola","St. Maarten"],"Departs December 20, 2026, from about $1,085 per person.","Availability changes, ask me")],
 mosaic=[("xc-caribbean","w2","Celebrity Xcel in the Caribbean"),("xc-exterior3","h2","Xcel at sunset"),("xc-exterior4","","Xcel at sea"),("xc-pool-club","w2","The Pool Club"),("xc-cabanas","","Cabanas"),
         ("xc-bazaar-carnival","w2","The Bazaar"),("xc-bora","h2","Bora"),("xc-mosaic-room","","Mosaic"),("xc-rooftop","w2","The Rooftop Garden"),("xc-hydra","","The Hydra Room")],
 credit=_CX_CREDIT,
 faqs=[("When does Celebrity Xcel sail from Miami?","From November 2026 to April 2027, with seven-night Caribbean cruises."),
  ("How much is a Celebrity Xcel cruise from Miami?","Cruiseweb lists starting fares from about $978 to $1,125 per person for seven nights, with taxes and fees included."),
  ("Which Caribbean ports does Xcel visit?","Depending on the route: Nassau, Cozumel, George Town, Charlotte Amalie, St. John's, Tortola, Philipsburg and Puerto Plata."),
  ("Is Xcel good for a first cruise?","Yes for adults and couples. Families with small children may prefer Royal Caribbean or Carnival."),
  ("When does Xcel return to Fort Lauderdale?","In November 2027, with six- to eight-night Caribbean cruises."),
  ("Are holiday sailings more expensive?","Yes. Holiday weeks such as December 20 cost more and sell out early.")],
 related=_xrel("cruises/celebrity-xcel-caribbean-from-miami-2026-2027")))

_IMGD = 'rci'
