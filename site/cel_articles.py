# Celebrity Cruises articles (Celebrity Edge): ship guide, line comparison, dining, Alaska 2027, Australia/New Zealand.
# Executed from build.py after rci2_articles.py. Reuses rx_page/mtip/mfacts from rci_articles.py with image folder img/cel.
_IMGD = 'cel'
_CX_CREDIT = "All photos: Celebrity Cruises."
_CX_NOTE = '<p><em>Details last checked in December 2026. Celebrity Cruises changes schedules, venues and prices, so confirm everything before you book.</em></p>'

def cf(name, alt, cap):
    return '<figure>'+_ri(name,alt)+'<figcaption>'+cap+' Photo: Celebrity Cruises.</figcaption></figure>'
def cduo(a, b, tall=False):
    out = '<div class="cf-duo mx-duo'+(' tall' if tall else '')+'">'
    for name, alt, cap in (a, b):
        out += '<figure>'+_ri(name,alt)+'<figcaption>'+cap+' Photo: Celebrity Cruises.</figcaption></figure>'
    return out+'</div>'

_CX_SERIES = [("Celebrity Edge: ship guide","/cruises/celebrity-edge-ship-guide/"),
 ("Celebrity vs Royal Caribbean and Carnival","/cruises/celebrity-vs-royal-caribbean-and-carnival/"),
 ("Celebrity Edge restaurants and bars","/cruises/celebrity-edge-restaurants-and-bars/"),
 ("Celebrity Edge in Alaska, 2027","/cruises/celebrity-edge-alaska-2027-from-seattle/"),
 ("Celebrity Edge in Australia and New Zealand","/cruises/celebrity-edge-australia-new-zealand/")]
_CX_EXTRA = [("Royal Caribbean Alaska cruises 2027","/cruises/royal-caribbean-alaska-cruises-2027/"),("Carnival cruise line review","/cruises/carnival-cruise-line-review/"),("Cruises from Miami","/cruises/cruises-from-miami/")]
def _crel(slug):
    me = "/"+slug+"/"
    return [x for x in _CX_SERIES if x[1] != me][:4] + _CX_EXTRA[:3]

_CX_SHIPLINK = '<a href="/cruises/celebrity-edge-ship-guide/">Celebrity Edge ship guide</a>'

# ---------------------------------------------------------------- 1. Ship guide
_c1 = (
 '<h2>Celebrity Edge: the short version</h2>'
 '<p class="big">Celebrity Edge is a modern, adults-leaning ship with glass-walled cabins, a floating platform called the Magic Carpet and a dining scene that is a step above the big mainstream lines.</p>'
 '<p>Edge entered service in December 2018 and was named best new cruise ship in 2019. She has about 130,000 gross tons, is about 1,004 feet long and carries about 2,900 guests at double occupancy in 1,467 staterooms across 14 guest decks. In summer 2027 she sails seven-night Alaska cruises from Seattle, which is why she matters for US travelers.</p>'
 + cf("ed-endicott-aerial","Aerial view of Celebrity Edge in Endicott Arm, Alaska, with the EDGE sign on the top deck","Celebrity Edge in Alaska.")

 + '<h2>The Magic Carpet</h2>'
 '<p>The Magic Carpet is an orange platform of nearly 2,000 square feet that juts out from the starboard side and moves up and down the ship. In port it lowers to the waterline and works as a boarding point for tenders. On sea days it rises to the pool deck as a second bar with open ocean views. In the evening it sits in between and hosts dinner or cocktails outdoors. Guests cannot ride it while it is moving.</p>'
 + cduo(("ed-alaska-deck","Guests looking at a glacier from an Alaska viewing deck on Celebrity Edge","Glacier viewing from the deck."),("ed-sunset-walk","Sunset over the sea from the upper deck walking path of Celebrity Edge","The upper deck at sunset."))
 + '<h2>Cabins with Infinite Veranda</h2>'
 '<p>Most outside cabins on Edge are Infinite Veranda staterooms, more than 900 of them. Instead of a regular open balcony, the veranda is a glass-enclosed porch that Celebrity says adds about 23 percent more floor space. A button lowers the upper window section so you can get fresh air while the room stays air-conditioned. One thing to know: standard staterooms have showers, not tubs, and fewer closets than older ships, which allowed bigger bathrooms.</p>'
 + mtip("For solo travelers","Edge has 16 single staterooms with Infinite Veranda, so one person does not have to pay for a double cabin.")
 + '<h2>Eating, drinking and shows</h2>'
 '<p>The ship has a mix of included restaurants and extra-fee specialty spots such as Fine Cut Steakhouse and Eden. We cover them in a separate guide: <a href="/cruises/celebrity-edge-restaurants-and-bars/">Celebrity Edge restaurants and bars</a>. Evening entertainment includes production shows in the theater and the Eden showroom.</p>'
 + cduo(("ed-show-lights","A stage production with dancers and laser lights in the theater of Celebrity Edge","A production show."),("ed-show-dance","Dancers in red costumes performing on stage on Celebrity Edge","Live dance on stage."))
 + '<h2>Spa and quiet corners</h2>'
 '<p>The spa is large and offers massages, facials, acupuncture and a salon and barber. Edge also has over 4,000 pieces of art on board, which gives the public spaces a gallery feel, like the chandelier staircase in the spa area.</p>'
 + cf("ed-spa","A white spiral staircase with a tall hanging chandelier of gold discs on Celebrity Edge","The chandelier staircase.")
 + '<h2>Where Edge sails</h2>'
 '<p>Edge is in Australia and New Zealand through early 2027, then repositions through Honolulu and Vancouver to Seattle. From May to September 2027 she sails seven-night Alaska cruises, and in October 2027 she returns to Sydney. Read the two regional guides: <a href="/cruises/celebrity-edge-alaska-2027-from-seattle/">Celebrity Edge in Alaska</a> and <a href="/cruises/celebrity-edge-australia-new-zealand/">Celebrity Edge in Australia and New Zealand</a>.</p>'
 '<h2>Her newer sister ship</h2>'
 '<p>Celebrity Xcel is the newest and largest ship in the Edge Series and sails Caribbean cruises from Miami in winter. See the <a href="/cruises/celebrity-xcel-ship-guide/">Celebrity Xcel ship guide</a>.</p>'
 '<h2>Who should book Celebrity Edge</h2>'
 '<p>Edge fits couples, friends and adult travelers who like good food, design and a calmer ship. Families can sail, and Celebrity has a Camp at Sea program for ages 3 to 12, but the ship is not built around slides and kids\' attractions the way Royal Caribbean is. Not sure which line fits you? Read <a href="/cruises/celebrity-vs-royal-caribbean-and-carnival/">Celebrity vs Royal Caribbean and Carnival</a>.</p>'
 + _CX_NOTE)
rx_page(dict(
 slug="cruises/celebrity-edge-ship-guide", crumb="Celebrity Edge ship guide",
 title="Celebrity Edge Ship Guide: Magic Carpet, Cabins, Dining, Where She Sails | Wonderlocity",
 desc="Celebrity Edge ship guide: the Magic Carpet, Infinite Veranda cabins, dining, spa, who the ship suits and where she sails, including Alaska from Seattle in 2027.",
 hero="ed-endicott-ship", hero_pos="50% 55%", hero_pos_m="50% 55%",
 kicker="Celebrity Cruises &middot; Edge Series", h1="Celebrity Edge: ship guide",
 short="Celebrity Edge",
 stats=[("About 130,000","gross tons"),("About 2,900","guests"),("1,467","staterooms"),("2018","entered service")],
 lede="A modern ship for adults who like design and good food. Here is what Edge is like on board, who she suits and where she sails.",
 pills=['<b>Magic Carpet</b> platform','<b>Infinite Veranda</b> cabins','Alaska from Seattle in 2027'],
 scores=[("Food &amp; drink",5,"Strong specialty restaurants and bars"),("Design &amp; calm",5,"Modern spaces, art, quieter feel"),("Couples &amp; friends",5,"Built around adult travelers"),("Families with kids",3,"Camp at Sea, but fewer kid attractions"),("Alaska scenery",5,"Seattle sailings in summer 2027"),("Value",3,"Fares usually above mainstream lines")],
 body_html=_c1,
 price="$805", price_label="Alaska cruises on Edge from",
 price_note="Seven-night Alaska sailing from Seattle in 2027, taxes and fees included, as listed by Cruiseweb. Fares change, ask for today's price.",
 side=[("Ship","Celebrity Edge"),("Entered service","December 2018"),("Guests","About 2,900 (double)"),("Summer 2027","Alaska from Seattle"),("Signature","Magic Carpet, Infinite Veranda")],
 alt_h="Is Edge the right ship?", alt_p="Tell me who is traveling and your budget and I will compare Celebrity with other lines.",
 jump="See sailings",
 mosaic=[("ed-endicott-aerial","w2","Celebrity Edge from above in Endicott Arm"),("ed-milford","h2","Celebrity Edge in Milford Sound"),("ed-sydney-opera","","Edge in Sydney"),("ed-spa","w2","The spa chandelier staircase"),("ed-eden","","Dining at Eden"),
         ("ed-sunset-walk","w2","Sunset on the upper deck"),("ed-show-lights","h2","A production show"),("ed-auckland","","Edge in Auckland"),("ed-finecut-steak","w2","Steak at Fine Cut"),("ed-endicott-ship","","Edge in the fjord")],
 credit=_CX_CREDIT,
 faqs=[("What is Celebrity Edge?","Celebrity Edge is a Celebrity Cruises ship that entered service in December 2018. She has about 130,000 gross tons and carries about 2,900 guests at double occupancy."),
  ("What is the Magic Carpet on Celebrity Edge?","It is an orange platform of nearly 2,000 square feet on the side of the ship that moves between decks. It works as a tender boarding point in port, a bar on sea days and an outdoor dinner spot in the evening."),
  ("What is an Infinite Veranda stateroom?","It is a cabin with a glass-enclosed porch instead of a regular balcony. A button lowers the upper window section for fresh air, and Celebrity says it adds about 23 percent more floor space."),
  ("Where does Celebrity Edge sail in 2027?","Edge sails Australia and New Zealand in early 2027, Alaska from Seattle from May to September 2027, and returns to Sydney in October 2027."),
  ("Is Celebrity Edge good for kids?","Celebrity has Camp at Sea for ages 3 to 12, but the ship focuses on adult travelers. Families who want slides and big attractions often prefer Royal Caribbean or Carnival."),
  ("How much does a cruise on Celebrity Edge cost?","A seven-night Alaska sailing from Seattle in 2027 was listed from about $805 per person with taxes and fees. Prices depend on cabin and date, so ask for a quote.")],
 related=_crel("cruises/celebrity-edge-ship-guide")))

# ---------------------------------------------------------------- 2. Celebrity vs Royal Caribbean and Carnival
_c2 = (
 '<h2>The short answer</h2>'
 '<p class="big">Celebrity is the calmer, more upscale choice, Royal Caribbean is the family attraction park, and Carnival is usually the budget-friendly party line.</p>'
 '<p>All three sail from Florida, so the real question is the kind of vacation you want. Here is how they differ, using published comparisons from The Points Guy and Royal Caribbean Blog plus the ship details in our guides.</p>'
 + cf("ed-auckland","Celebrity Edge sailing into Auckland harbor under a blue sky","Celebrity Edge in Auckland.")
 + '<h2>Side by side</h2>'
 '<table class="cf-zones"><tr><th></th><th>Celebrity</th><th>Royal Caribbean</th><th>Carnival</th></tr>'
 '<tr><td>Feels like</td><td>Upscale, calm, design-led</td><td>Big, active, attractions</td><td>Casual, fun, value</td></tr>'
 '<tr><td>Typical guest</td><td>Adults, many Gen X and boomers</td><td>Families and groups</td><td>Families and friends</td></tr>'
 '<tr><td>Fares</td><td>Usually highest</td><td>Mid to high on new ships</td><td>Usually lowest</td></tr>'
 '<tr><td>Attractions</td><td>Rooftop Garden, Lawn Club, adults-only pools</td><td>Water parks, slides, zip lines, surf simulators</td><td>Water slides, activities, themed areas</td></tr>'
 '<tr><td>Kids</td><td>Camp at Sea, ages 3-12</td><td>Adventure Ocean, ages 3-12, nurseries</td><td>Camp Ocean, strong family focus</td></tr>'
 '<tr><td>Entertainment</td><td>Upscale lounges and original shows</td><td>High-energy shows and nightlife</td><td>Comedy, music, deck parties</td></tr></table>'
 + mtip("Carnival column","The Carnival column is my summary of the line for comparison. Read our <a href=\"/cruises/carnival-cruise-line-review/\">Carnival review</a> for ship-by-ship details.")
 + '<h2>What is included in the fare</h2>'
 '<p>Celebrity\'s All Included rate bundles a drink package and basic Wi-Fi, and you can upgrade either one in the Cruise Planner. Celebrity has two drink package tiers, while Royal Caribbean has one. Both lines charge extra for steakhouses and other specialty restaurants. Always compare what is in the fare, not only the headline price.</p>'
 '<h2>Ships and size</h2>'
 '<p>Royal Caribbean runs the largest ships in the world, such as <a href="/cruises/icon-of-the-seas-from-miami/">Icon of the Seas</a>. Celebrity\'s ships are smaller. The Edge Series has about 2,900 guests on <a href="/cruises/celebrity-edge-ship-guide/">Celebrity Edge</a>. A smaller ship usually means shorter lines and a quieter feel.</p>'
 + cduo(("ed-sydney-bridge","Celebrity Edge docked next to Sydney Harbour Bridge","Edge in Sydney."),("ed-sunset-walk","Sunset from the upper deck of Celebrity Edge","Edge at sunset."))
 + '<h2>Dining</h2>'
 '<p>Both lines have a few complimentary restaurants and charge extra for specialty venues. Royal Caribbean offers more free casual choices on its newest ships. The Points Guy says Celebrity\'s specialty restaurants are a notch above in quality and ambience. See <a href="/cruises/celebrity-edge-restaurants-and-bars/">Celebrity Edge restaurants and bars</a>.</p>'
 '<h2>Itineraries</h2>'
 '<p>Royal Caribbean has a strong Caribbean and Bahamas focus, including its private island, <a href="/cruises/perfect-day-at-cococay-guide/">Perfect Day at CocoCay</a>. Celebrity sails the Caribbean mainly in winter and Europe from April to October, and Edge visits <a href="/cruises/celebrity-edge-alaska-2027-from-seattle/">Alaska in summer 2027</a>.</p>'
 '<h2>Which one should you pick?</h2>'
 '<table class="cf-zones"><tr><th>If you want</th><th>Pick</th></tr>'
 '<tr><td>A calm, adult-leaning trip with good food</td><td>Celebrity</td></tr>'
 '<tr><td>Slides, shows and something for every age</td><td>Royal Caribbean</td></tr>'
 '<tr><td>The lowest fare and a casual party</td><td>Carnival</td></tr>'
 '<tr><td>Alaska with a modern ship</td><td>Celebrity or Royal Caribbean</td></tr></table>'
 '<p>Give me your dates, who is traveling and your budget, and I will price the same week on each line.</p>'
 + _CX_NOTE)
rx_page(dict(
 slug="cruises/celebrity-vs-royal-caribbean-and-carnival", crumb="Celebrity vs Royal Caribbean and Carnival",
 title="Celebrity vs Royal Caribbean vs Carnival: Which Cruise Line Fits You? | Wonderlocity",
 desc="Celebrity vs Royal Caribbean vs Carnival: who each line is for, ships, fares, what is included, kids, dining and itineraries, plus how to choose.",
 hero="ed-auckland", hero_pos="50% 50%", hero_pos_m="45% 50%",
 kicker="Cruise lines compared", h1="Celebrity vs Royal Caribbean and Carnival",
 short="Celebrity",
 stats=[("Upscale","Celebrity"),("Attractions","Royal Caribbean"),("Value","Carnival"),("Free","price comparison")],
 lede="Three popular lines, three different vacations. Here is who each one is for and how to pick.",
 pills=['<b>Calm</b> Celebrity','<b>Big</b> Royal Caribbean','<b>Value</b> Carnival'],
 body_html=_c2,
 price="Ask me", price_label="Same week, three lines",
 price_note="I will price the same dates on each line so you can compare fares and what is included.",
 side=[("Celebrity","Upscale and calm"),("Royal Caribbean","Big attractions"),("Carnival","Casual value"),("Alaska","Celebrity or Royal"),("Families","Royal or Carnival")],
 alt_h="Not sure which line?", alt_p="Send me your dates, budget and who is traveling for a free comparison.",
 jump="Get a comparison",
 mosaic=[("ed-auckland","w2","Celebrity Edge in Auckland"),("ed-sydney-bridge","h2","Edge in Sydney"),("ed-endicott-bow","","Edge in Endicott Arm"),("ed-eden","w2","Dining at Eden"),("ed-spa","","Spa staircase"),
         ("ed-sunset-walk","w2","Sunset on deck"),("ed-show-dance","h2","Live dance"),("ed-milford","","Edge in Milford Sound"),("ed-finecut-steak","w2","Steak at Fine Cut"),("ed-sydney-night","","Edge in Sydney at night")],
 credit=_CX_CREDIT,
 faqs=[("Is Celebrity better than Royal Caribbean?","Neither is better for everyone. Celebrity is calmer and more upscale with smaller ships, while Royal Caribbean has bigger ships and more attractions for families."),
  ("Is Celebrity more expensive than Royal Caribbean?","Celebrity fares are generally higher, especially on Edge Series ships, though The Points Guy notes the gap has narrowed and Icon of the Seas fares are often similar."),
  ("Is Celebrity good for families?","It can work. Celebrity has Camp at Sea for ages 3 to 12, but there are fewer kids in general and fewer attractions than on Royal Caribbean."),
  ("What is included in a Celebrity fare?","Celebrity's All Included rate bundles a drink package and basic Wi-Fi, which you can upgrade. Specialty restaurants cost extra."),
  ("Which line is best for Alaska?","Both Celebrity and Royal Caribbean sail Alaska. Celebrity Edge sails from Seattle in summer 2027, and Royal Caribbean has several ships there too."),
  ("Which line is cheapest?","Carnival is usually the lowest fare of the three, but compare what is included and the cabin type before deciding.")],
 related=_crel("cruises/celebrity-vs-royal-caribbean-and-carnival")))

# ---------------------------------------------------------------- 3. Restaurants and bars
_c3 = (
 '<h2>Dining on Celebrity Edge: the short version</h2>'
 '<p class="big">Edge has a few included restaurants and a strong set of extra-fee specialty spots, led by Fine Cut Steakhouse and Eden.</p>'
 '<p>Celebrity says its specialty restaurants are a step up in quality, and the ship is designed around spaces where you linger. Prices below come from published guides and change, so ask me before you budget.</p>'
 + cf("ed-eden","Guests dining in the multi-level Eden restaurant with a glass wall and ocean view on Celebrity Edge","Eden, at the stern of the ship.")
 + '<h2>Eden</h2>'
 '<p>Eden is a multi-level space at the stern with a restaurant, a cocktail bar, a nook for lunch and coffee and a showroom. The restaurant has panoramic views behind the ship and fills up early. The showroom has a show with dancers and aerialists, and the bar is known for theatrical drinks, such as one served in a wooden box that releases applewood smoke. Eden is a specialty venue with an extra charge.</p>'
 + '<h2>Fine Cut Steakhouse</h2>'
 '<p>Fine Cut Steakhouse is on Deck 5. One guide lists it at about <strong>$50 to $70 per person</strong>, plus an 18 percent gratuity. Menu highlights include a 16-ounce bone-in ribeye, filet mignon with black truffle butter, seafood and a salted caramel cheesecake.</p>'
 + cduo(("ed-finecut-steak","A steak with sauce being poured at Fine Cut Steakhouse on Celebrity Edge","Steak at Fine Cut."),("ed-finecut-starter","A plated starter with a candle and red wine at Fine Cut Steakhouse","A starter at Fine Cut."))
 + '<h2>Blu, for AquaClass guests</h2>'
 '<p>Blu is a restaurant exclusive to AquaClass guests, with no extra charge for them. AquaClass is Celebrity\'s upgraded cabin category with wellness perks. If you book a regular cabin, you cannot eat at Blu.</p>'
 + cf("ed-blu","A seared fish dish with a glass of white wine and blue glassware at Blu on Celebrity Edge","A dish at Blu.")
 + '<h2>Other specialty spots</h2>'
 '<p>Other extra-cost venues include Raw on 5, Le Petit Chef at Le Grand Bistro, Cafe al Bacio and the Rooftop Garden Grill. One guide says specialty a la carte menus start around $60 per person.</p>'
 + mtip("Budget tip","Pick one or two special dinners rather than every night. Ask me if a dining package is worth it for your sailing.")
 + '<h2>Bars and the Magic Carpet</h2>'
 '<p>The <a href="/cruises/celebrity-edge-ship-guide/">Magic Carpet</a> acts as a bar on sea days, and Eden has the cocktail bar with theatrical drinks. Celebrity\'s All Included fare bundles a drink package, which you can upgrade, so check what your fare covers before buying more.</p>'
 + '<h2>Which meals to book first</h2>'
 '<table class="cf-zones"><tr><th>Venue</th><th>Good for</th><th>Cost</th></tr>'
 '<tr><td>Fine Cut Steakhouse</td><td>A special-occasion dinner</td><td>Extra, about $50-70</td></tr>'
 '<tr><td>Eden</td><td>Sea views and cocktails</td><td>Extra</td></tr>'
 '<tr><td>Blu</td><td>AquaClass guests</td><td>Included for them</td></tr>'
 '<tr><td>Rooftop Garden Grill</td><td>Casual dinner outside</td><td>Extra</td></tr></table>'
 + _CX_NOTE)
rx_page(dict(
 slug="cruises/celebrity-edge-restaurants-and-bars", crumb="Celebrity Edge restaurants and bars",
 title="Celebrity Edge Restaurants and Bars: Fine Cut, Eden, Blu and Prices | Wonderlocity",
 desc="Celebrity Edge dining guide: Fine Cut Steakhouse, Eden, Blu for AquaClass, other specialty restaurants, bars and what costs extra.",
 hero="ed-eden", hero_pos="50% 40%", hero_pos_m="50% 40%",
 kicker="Celebrity Cruises &middot; Dining", h1="Celebrity Edge restaurants and bars",
 short="Celebrity Edge dining",
 stats=[("$50-70","Fine Cut, per person"),("Deck 5","Fine Cut Steakhouse"),("AquaClass","Blu"),("Extra","most specialty")],
 lede="Where to eat on Celebrity Edge, what is worth booking and what costs extra.",
 pills=['<b>Fine Cut</b> steakhouse','<b>Eden</b> bar and restaurant','<b>Blu</b> for AquaClass'],
 body_html=_c3,
 price="$805", price_label="Alaska cruises on Edge from",
 price_note="Seven-night Alaska sailing from Seattle in 2027, taxes and fees included, as listed by Cruiseweb. Dining costs are extra.",
 side=[("Steakhouse","Fine Cut, Deck 5"),("Cost","About $50-70, plus 18% gratuity"),("Included","Blu (AquaClass)"),("Bar","Eden cocktail bar"),("Magic Carpet","Bar on sea days")],
 alt_h="Planning dinners?", alt_p="I can tell you which meals to prebook for your sailing.",
 jump="Get priced",
 mosaic=[("ed-eden","w2","Eden restaurant"),("ed-finecut-steak","h2","Steak at Fine Cut"),("ed-blu","","A dish at Blu"),("ed-finecut-starter","w2","A starter at Fine Cut"),("ed-spa","","Spa staircase"),
         ("ed-sunset-walk","w2","Upper deck at sunset"),("ed-show-lights","h2","A production show"),("ed-endicott-aerial","","Edge in Alaska"),("ed-show-dance","w2","Live dance"),("ed-auckland","","Edge in Auckland")],
 credit=_CX_CREDIT,
 faqs=[("What is the best restaurant on Celebrity Edge?","Fine Cut Steakhouse and Eden are the best-known specialty venues. Fine Cut is on Deck 5 and Eden is at the stern with sea views."),
  ("How much is Fine Cut Steakhouse?","One guide lists it at about $50 to $70 per person plus an 18 percent gratuity. Prices change, so confirm before you book."),
  ("What is Blu on Celebrity Edge?","Blu is a restaurant for AquaClass guests, included for them."),
  ("Is the food free on Celebrity?","The main dining rooms and buffet are included. Specialty restaurants cost extra."),
  ("Does Celebrity include drinks?","Celebrity's All Included rate bundles a drink package and basic Wi-Fi, and you can upgrade both."),
  ("What is Eden on Celebrity Edge?","Eden is a multi-level space at the stern with a restaurant, cocktail bar, coffee nook and showroom.")],
 related=_crel("cruises/celebrity-edge-restaurants-and-bars")))

# ---------------------------------------------------------------- 4. Alaska 2027 from Seattle
_c4 = (
 '<h2>Celebrity Edge in Alaska: the short version</h2>'
 '<p class="big">In summer 2027 Celebrity Edge sails seven-night Alaska cruises from Seattle, with a morning in Endicott Arm to see Dawes Glacier.</p>'
 '<p>Sailings run from May 21 to September 24, 2027, with about 19 departures. Some itineraries sail round trip from Seattle and others use Vancouver, so check the exact departure when you book.</p>'
 + cf("ed-endicott-aerial","Celebrity Edge from above in Endicott Arm, Alaska with turquoise water and mountains","Celebrity Edge in Endicott Arm.")

 + '<h2>A sample itinerary: June 25, 2027</h2>'
 '<p>This is the seven-night Dawes Glacier sailing round trip from Seattle that departs on Friday, June 25, 2027. Other dates are similar, but ports can change.</p>'
 '<table class="cf-zones"><tr><th>Day</th><th>Port</th><th>Times</th></tr>'
 '<tr><td>1 Fri</td><td>Seattle</td><td>Depart 4:00 PM</td></tr>'
 '<tr><td>2 Sat</td><td>At sea</td><td></td></tr>'
 '<tr><td>3 Sun</td><td>Ketchikan</td><td>6:00 AM - 4:00 PM</td></tr>'
 '<tr><td>4 Mon</td><td>Endicott Arm and Dawes Glacier</td><td>5:30 AM - 10:00 AM</td></tr>'
 '<tr><td>4 Mon</td><td>Juneau</td><td>1:30 PM - 10:00 PM</td></tr>'
 '<tr><td>5 Tue</td><td>Skagway</td><td>6:30 AM - 6:00 PM</td></tr>'
 '<tr><td>5 Tue</td><td>Inside Passage cruising</td><td>6:30 PM - 10:30 PM</td></tr>'
 '<tr><td>6 Wed</td><td>At sea</td><td></td></tr>'
 '<tr><td>7 Thu</td><td>Victoria, British Columbia</td><td>5:30 PM - 11:59 PM</td></tr>'
 '<tr><td>8 Fri</td><td>Seattle</td><td>Arrive 6:00 AM</td></tr></table>'
 + mtip("Why Victoria?","A US law requires foreign-flagged ships on round trips from a US port to call at a foreign port, which is why Victoria, British Columbia, is on the list. You will need your passport.")
 + '<h2>Endicott Arm and Dawes Glacier</h2>'
 '<p>Day 4 is the highlight. Edge enters Endicott Arm early in the morning, a narrow fjord with steep mountains, floating ice and turquoise water, and sails toward Dawes Glacier before heading on to Juneau in the afternoon. Dress warm and get a spot on deck early, since you only have a few hours.</p>'
 + cduo(("ed-endicott-ship","Celebrity Edge sailing through turquoise water in Endicott Arm with mountains behind","Edge in the fjord."),("ed-endicott-bow","Front view of Celebrity Edge in Endicott Arm with floating ice","Floating ice and mountains."))
 + cf("ed-alaska-deck","Guests on a viewing deck looking toward a glacier in Alaska","Watching the glacier from the deck.")
 + '<h2>How much does it cost?</h2>'
 '<p>Cruiseweb lists seven-night Alaska sailings from Seattle starting at about <strong>$805 per person</strong>, taxes and fees included. For the June 25, 2027 sailing, Gangwaze listed these starting fares per person:</p>'
 '<table class="cf-zones"><tr><th>Cabin</th><th>From</th></tr><tr><td>Inside</td><td>$1,071</td></tr><tr><td>Ocean view</td><td>$1,668</td></tr><tr><td>Balcony</td><td>$1,922</td></tr><tr><td>Suite</td><td>$3,599</td></tr></table>'
 '<p>Prices change often and depend on the date, so treat these as examples. Add flights to Seattle, a hotel night, drinks upgrades, specialty dining and excursions.</p>'
 '<h2>Choosing a cabin for Alaska</h2>'
 '<p>A veranda or balcony cabin lets you watch the fjord from your room. Edge\'s <a href="/cruises/celebrity-edge-ship-guide/">Infinite Veranda cabins</a> have a glass-enclosed porch that you can open at the top. An inside cabin saves money if you plan to spend the day on deck.</p>'
 '<h2>Compare with Royal Caribbean</h2>'
 '<p>Royal Caribbean also sails Alaska in 2027. See our guide to <a href="/cruises/royal-caribbean-alaska-cruises-2027/">Royal Caribbean Alaska cruises</a>. Celebrity is calmer and more adult-focused, Royal Caribbean is livelier and kid-friendly. See <a href="/cruises/celebrity-vs-royal-caribbean-and-carnival/">Celebrity vs Royal Caribbean and Carnival</a>.</p>'
 + _CX_NOTE)
rx_page(dict(
 slug="cruises/celebrity-edge-alaska-2027-from-seattle", crumb="Celebrity Edge in Alaska, 2027",
 title="Celebrity Edge Alaska 2027 From Seattle: Endicott Arm, Itinerary, Cost | Wonderlocity",
 desc="Celebrity Edge Alaska cruises from Seattle in 2027: sample 7-night itinerary with Endicott Arm and Dawes Glacier, Ketchikan, Juneau, Skagway and Victoria, plus fares from about $805.",
 hero="ed-endicott-ship", hero_pos="50% 50%", hero_pos_m="50% 50%",
 kicker="Celebrity Cruises &middot; Alaska", h1="Celebrity Edge in Alaska, 2027",
 short="Celebrity Edge Alaska",
 stats=[("7","nights"),("May-Sep","2027 season"),("Seattle","homeport"),("From $805","per person")],
 lede="A modern ship, a morning in Endicott Arm and four Alaska ports. Here is the itinerary, what it costs and how to choose a cabin.",
 pills=['Fares <b>from about $805</b>','<b>Endicott Arm</b> and Dawes Glacier','Round trip from Seattle'],
 scores=[("Scenery",5,"Fjord, glacier, Inside Passage"),("Ports",4,"Ketchikan, Juneau, Skagway, Victoria"),("Ship comfort",5,"Modern Edge Series ship"),("Kids",3,"Camp at Sea, fewer kid attractions"),("Easy to reach",4,"Seattle is a major airport"),("Value",3,"Mid to premium fares")],
 body_html=_c4,
 price="$805", price_note="Seven-night Alaska sailing from Seattle in 2027, taxes and fees included, as listed by Cruiseweb. Fares change, ask for today's price.",
 side=[("Ship","Celebrity Edge"),("Homeport","Seattle (some from Vancouver)"),("Season","May 21 - Sep 24, 2027"),("Ports","Ketchikan, Juneau, Skagway, Victoria"),("Highlight","Endicott Arm and Dawes Glacier")],
 alt_h="Planning Alaska?", alt_p="I can pick the sailing, cabin and flights to Seattle for you.",
 jump="See the itinerary", itin_h="Celebrity Edge Alaska sailings", itin_sub="Seven-night cruises in summer 2027. Ask me for dates and prices.",
 cards=[("7","nights","ed-endicott-aerial","Alaska Dawes Glacier",["Ketchikan","Endicott Arm","Juneau","Skagway"],"Round trip from Seattle, with Victoria, British Columbia, on the way back.","Check live dates and ports"),
        ("7","nights","ed-endicott-bow","Alaska from Vancouver",["Vancouver","Endicott Arm","Juneau"],"Some Edge sailings use Vancouver. Ask me which departures are available.","Availability changes, ask me")],
 mosaic=[("ed-endicott-aerial","w2","Celebrity Edge from above in Endicott Arm"),("ed-endicott-ship","h2","Edge in the fjord"),("ed-endicott-bow","","Floating ice and mountains"),("ed-alaska-deck","w2","Glacier viewing from the deck"),("ed-sunset-walk","","Sunset on the upper deck"),
         ("ed-spa","w2","The spa staircase"),("ed-eden","h2","Dining at Eden"),("ed-finecut-steak","","Steak at Fine Cut"),("ed-show-lights","w2","A production show"),("ed-blu","","A dish at Blu")],
 credit=_CX_CREDIT,
 faqs=[("When does Celebrity Edge sail Alaska?","Celebrity Edge sails seven-night Alaska cruises from Seattle between May 21 and September 24, 2027."),
  ("What is Dawes Glacier?","Dawes Glacier is in Endicott Arm. Edge cruises the fjord on the morning of day 4 before reaching Juneau in the afternoon."),
  ("How much is a Celebrity Alaska cruise in 2027?","Cruiseweb lists seven-night sailings from about $805 per person with taxes. A June 25 sailing was listed from $1,071 inside, $1,668 ocean view, $1,922 balcony and $3,599 suite."),
  ("Why does the cruise stop in Victoria?","Foreign-flagged ships on round trips from a US port must call at a foreign port, so Victoria, British Columbia, is included. Bring your passport."),
  ("Which Alaska ports does Celebrity Edge visit?","A sample June sailing visits Ketchikan, Endicott Arm and Dawes Glacier, Juneau, Skagway and Victoria."),
  ("Is Celebrity or Royal Caribbean better for Alaska?","Both sail Alaska. Celebrity is calmer and more adult-focused. Royal Caribbean is livelier and more kid-friendly.")],
 related=_crel("cruises/celebrity-edge-alaska-2027-from-seattle")))

# ---------------------------------------------------------------- 5. Australia and New Zealand
_c5 = (
 '<h2>Celebrity Edge in Australia and New Zealand: the short version</h2>'
 '<p class="big">Celebrity Edge spends the southern summer in Australia and New Zealand, with cruises from Sydney that visit places like Auckland and Milford Sound.</p>'
 '<p>This is a long-haul trip for US travelers. It works best as a once-in-a-lifetime vacation with extra days in Sydney before or after the cruise. Edge is in the region through early 2027 and returns to Sydney in October 2027 for another Australian season.</p>'
 + cf("ed-sydney-opera","Celebrity Edge in Sydney with the Opera House behind","Celebrity Edge in Sydney.")
 + '<h2>Sydney</h2>'
 '<p>Ships can dock close to the Sydney Harbour Bridge and the Opera House, so you can step off and walk through The Rocks. Some itineraries have an overnight in Sydney, which gives you an evening in the city.</p>'
 + cduo(("ed-sydney-bridge","Celebrity Edge docked beside the Sydney Harbour Bridge","Docked beside the bridge."),("ed-sydney-night","Celebrity Edge in Sydney at night with city lights","Sydney at night."))
 + '<h2>Auckland</h2>'
 '<p>Auckland is New Zealand\'s largest city. The ship docks right by the downtown skyline, so you can walk to the waterfront and Sky Tower area.</p>'
 + cf("ed-auckland","Celebrity Edge in Auckland harbor with the city skyline behind","Edge arriving in Auckland.")
 + '<h2>Milford Sound</h2>'
 '<p>On some New Zealand itineraries Edge cruises Milford Sound in Fiordland, a fjord with steep green peaks and waterfalls. It is scenic cruising rather than a port, so plan to spend the time on deck.</p>'
 + cf("ed-milford","The bow of Celebrity Edge in Milford Sound with a waterfall and mountains","Edge in Milford Sound.")
 + mtip("Time zones and flights","Flights from the US East Coast to Sydney are long and cross the date line. Allow rest days, and book your flights through me together with the cruise if you like.")
 + '<h2>How much does it cost?</h2>'
 '<p>I do not have a current published fare to quote for these sailings. Prices depend on the itinerary, length and cabin, and the long flights add to the budget. Ask me for a quote on your dates.</p>'
 '<h2>Alaska instead?</h2>'
 '<p>If you want a Celebrity Edge cruise that is easier to reach from the US, see <a href="/cruises/celebrity-edge-alaska-2027-from-seattle/">Celebrity Edge in Alaska</a>. Read the full <a href="/cruises/celebrity-edge-ship-guide/">Celebrity Edge ship guide</a> for what the ship is like.</p>'
 + _CX_NOTE)
rx_page(dict(
 slug="cruises/celebrity-edge-australia-new-zealand", crumb="Celebrity Edge in Australia and New Zealand",
 title="Celebrity Edge Australia and New Zealand: Sydney, Auckland, Milford Sound | Wonderlocity",
 desc="Celebrity Edge in Australia and New Zealand: Sydney, Auckland and Milford Sound, when she sails the region, and how to plan a long-haul cruise from the US.",
 hero="ed-sydney-opera", hero_pos="50% 55%", hero_pos_m="50% 55%",
 kicker="Celebrity Cruises &middot; Australia and New Zealand", h1="Celebrity Edge in Australia and New Zealand",
 short="Celebrity Edge Australia and New Zealand",
 stats=[("Sydney","homeport"),("Auckland","port"),("Milford Sound","scenic cruising"),("Long-haul","from the US")],
 lede="Sydney, Auckland and the fjords of New Zealand on a modern ship. Here is what to expect and how to plan it from the US.",
 pills=['<b>Sydney</b> and the Opera House','<b>Auckland</b> skyline','<b>Milford Sound</b>'],
 body_html=_c5,
 price="Ask me", price_label="Sailings priced on request",
 price_note="I do not have a current published fare for these sailings. Ask for a quote on your dates.",
 side=[("Ship","Celebrity Edge"),("Region","Australia and New Zealand"),("Returns","Sydney, October 2027"),("Highlights","Sydney, Auckland, Milford Sound"),("Trip type","Long-haul")],
 alt_h="Dreaming of Australia?", alt_p="I can plan the flights, hotel nights and the cruise as one trip.",
 jump="Plan this trip",
 mosaic=[("ed-sydney-opera","w2","Edge in Sydney with the Opera House"),("ed-milford","h2","Edge in Milford Sound"),("ed-sydney-night","","Sydney at night"),("ed-auckland","w2","Edge in Auckland"),("ed-sydney-bridge","","Beside the Harbour Bridge"),
         ("ed-endicott-aerial","w2","Edge in Alaska"),("ed-eden","h2","Dining at Eden"),("ed-sunset-walk","","Upper deck at sunset"),("ed-spa","w2","Spa staircase"),("ed-show-lights","","A production show")],
 credit=_CX_CREDIT,
 faqs=[("When does Celebrity Edge sail Australia and New Zealand?","Edge is in the region through early 2027 and returns to Sydney in October 2027 for another Australian season."),
  ("Which ports does Edge visit?","Photos and itineraries include Sydney, Auckland and Milford Sound, depending on the sailing."),
  ("Is Milford Sound a port?","On cruises it is scenic cruising in Fiordland, not a port stop. Spend the time on deck."),
  ("How long is the flight from the US?","Flights from the US East Coast to Sydney are long and cross the date line, so plan rest days."),
  ("How much does it cost?","Fares depend on itinerary and cabin. Ask me for a quote on your dates."),
  ("Is there an easier Celebrity Edge trip from the US?","Yes. Edge sails Alaska from Seattle in summer 2027.")],
 related=_crel("cruises/celebrity-edge-australia-new-zealand")))

_IMGD = 'rci'
