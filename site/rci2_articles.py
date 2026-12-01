# Royal Caribbean articles, batch 2: Perfect Day at CocoCay, Utopia of the Seas (x2), Alaska 2027.
# Executed from build.py after rci_articles.py (shares its helpers rx_page, rf, rduo, rtrio, mtip, mfacts, _rrel, _RX_EXTRA).

# =====================================================================
# 1. Perfect Day at CocoCay guide
# =====================================================================
_cc_body = (
 '<h2>Perfect Day at CocoCay: the short version</h2>'
 '<p class="big">Perfect Day at CocoCay is Royal Caribbean\'s private island in the Bahamas, and almost every Icon, Star and Utopia sailing stops here.</p>'
 '<p>The island is in the Berry Islands, about 55 miles northwest of Nassau and about 140 miles from Miami and Fort Lauderdale. It was once called Little Stirrup Cay. Royal Caribbean leases it for its own ships only, so there are no cars and no hotels, just beaches, pools, slides and a tram. Ships dock at a long pier, so there is no tendering.</p>'
 + rf("cc-aerial","Aerial view of Perfect Day at CocoCay with a cruise ship at the pier and a tethered balloon above the island","Perfect Day at CocoCay from the air.")
 + mfacts([("About 125","acres"),("55 mi","northwest of Nassau"),("Free","tram around the island")])
 + '<h2>What is free</h2>'
 '<p>A lot of the island costs nothing beyond your cruise fare. Beach chairs, swimming off the beaches and the lifeguards are free. So are <strong>Splashaway Bay</strong>, a kids\' splash area with five slides (42-inch minimum height), and <strong>Captain Jill\'s Galleon</strong>, a play area near the arrival plaza. <strong>Oasis Lagoon</strong> is a huge free freshwater pool with its own Snack Shack. <strong>Chill Island</strong> and <strong>South Beach</strong> have free admission, beach chairs and sports courts. Skipper\'s Grill and Chill Grill serve a free barbecue lunch, and towels, showers and restrooms are included.</p>'
 + rduo(("cc-pier","The colorful pier at Perfect Day at CocoCay with the island ahead","The pier at Arrivals."),("cc-ships-pier","Two Royal Caribbean ships docked at the pier of Perfect Day at CocoCay","Two ships in port."))
 + '<h2>What costs extra</h2>'
 '<p>The big thrills are paid add-ons. <strong>Thrill Waterpark</strong> has a ticket that covers the slides, the wave pool and the adventure pool. Its star is <strong>Daredevil\'s Peak</strong>, a 135-foot slide tower described as the tallest waterslide in North America (48-inch minimum height). The <strong>zip line</strong> is a 1,600-foot course in three segments. The <strong>Up, Up and Away</strong> balloon rises about 450 feet, but ask whether it is running on your date. <strong>Coco Beach Club</strong> is a day pass with a dedicated tram, beach chairs and a Mediterranean grill. Drinks are charged like on the ship, and a drinks package works at most island bars.</p>'
 + rf("cc-waterpark","The Thrill Waterpark at Perfect Day at CocoCay with colorful slides and the red Daredevil's Peak tower","Thrill Waterpark, with the Daredevil's Peak tower behind.")
 + mtip("Know before you go","Prices for day passes and cabanas change by sailing and by when you buy. One guide put the Coco Beach Club day pass at about $89 per person online, and said it can run above $200. Ask me what is worth paying for on your dates.")
 + '<h2>Overwater cabanas and Hideaway Beach</h2>'
 '<p>The most photographed spot is the row of overwater cabanas at Coco Beach Club. They are rentable for up to eight guests and include a butler, a minibar and a private slide into the sea. <strong>Hideaway Beach</strong> is an adults-only area that opened in January 2024, with ten cabanas that have butler service. Standard cabanas at Chill Island, South Beach and the waterpark seat eight and can add two more guests for about $50 each, according to one guide.</p>'
 + rf("cc-bungalows","Overwater cabanas at the Coco Beach Club on Perfect Day at CocoCay with turquoise water","Overwater cabanas at Coco Beach Club.")
 + '<h2>Tips for a better beach day</h2>'
 '<table class="cf-zones"><tr><th>Tip</th><th>Why</th></tr>'
 '<tr><td>Get off the ship early</td><td>Best chairs and the shortest lines for the slides.</td></tr>'
 '<tr><td>Bring sun gear</td><td>Sunscreen, hat, sunglasses and swimwear. Your SeaPass card pays for drinks and upgrades.</td></tr>'
 '<tr><td>Take a cabin towel</td><td>You can swap wet towels for dry ones on the island.</td></tr>'
 '<tr><td>Download the app</td><td>The Royal Caribbean app has the island map.</td></tr>'
 '<tr><td>Book the thrills early</td><td>Waterpark passes and cabanas can sell out, so buy them before you sail.</td></tr></table>'
 '<h2>Which ships go to CocoCay?</h2>'
 '<p>Many Royal Caribbean ships call here, including Icon of the Seas, Star of the Seas, Utopia of the Seas and Wonder of the Seas. See our ship guides: <a href="/cruises/icon-of-the-seas-from-miami/">Icon of the Seas</a>, <a href="/cruises/star-of-the-seas-from-port-canaveral/">Star of the Seas</a> and <a href="/cruises/utopia-of-the-seas-from-port-canaveral/">Utopia of the Seas</a>.</p>'

 + '<h2>How much does a cruise to CocoCay cost?</h2>'
 '<p>The island day is part of the cruise fare, so the price depends on the ship and the length. As a guide, a three-night Bahamas and Perfect Day sailing on Utopia of the Seas from Port Canaveral started around <strong>$595</strong> per person for an inside cabin when the ship launched in 2024, with the four-night version around $632. Seven-night Icon sailings from Miami cost more. See the ship pages for current examples.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/perfect-day-at-cococay-guide", crumb="Perfect Day at CocoCay guide",
 title="Perfect Day at CocoCay Guide: What Is Free, What Costs Extra | Wonderlocity",
 desc="Perfect Day at CocoCay, Royal Caribbean's private island in the Bahamas: free beaches and pools, Thrill Waterpark, Daredevil's Peak, Coco Beach Club cabanas and tips.",
 hero="cc-waterpark", hero_pos="50% 60%", hero_pos_m="50% 60%",
 kicker="Royal Caribbean &middot; Bahamas", h1="Perfect Day at CocoCay guide",
 short="Perfect Day at CocoCay",
 stats=[("About 125","acres"),("135 ft","Daredevil's Peak"),("5","kids' slides, free"),("Free","tram")],
 lede="Royal Caribbean's private island has free beaches and pools, a 135-foot slide tower and overwater cabanas. Here is what costs nothing, what is worth paying for and how to plan the day.",
 pills=['<b>Free</b> beaches and Oasis Lagoon','<b>Thrill Waterpark</b> is extra','Overwater cabanas'],
 body_html=_cc_body,
 price="$595", price_label="Cruises to CocoCay from",
 price_note="Inside cabin, 3-night Bahamas and Perfect Day on Utopia of the Seas from Port Canaveral at launch in 2024. Fares change, ask for today's price.",
 side=[("Where","Berry Islands, Bahamas"),("Distance","About 55 mi from Nassau"),("Free","Beaches, Oasis Lagoon, tram"),("Extra","Waterpark, zip line, cabanas"),("Ships","Icon, Star, Utopia and more")],
 alt_h="Planning a CocoCay day?", alt_p="I can help you choose the ship and what to prebook on the island.",
 jump="See itineraries",
 mosaic=[("cc-aerial","w2","Aerial view of Perfect Day at CocoCay"),("cc-waterpark","h2","Thrill Waterpark"),("cc-pier","","The pier at CocoCay"),("cc-bungalows","w2","Overwater cabanas at Coco Beach Club"),("cc-ships-pier","","Two ships at the pier"),
         ("cc-freedom-deck","w2","A Royal Caribbean pool deck seen from above"),("ic-st-cococay","h2","Icon and Star of the Seas at CocoCay"),("cc-pier","","Arriving at the pier"),("cc-waterpark","w2","Slides at the Thrill Waterpark"),("cc-aerial","","The island and the pier")],
 credit=_RX_CREDIT,
 faqs=[("Where is Perfect Day at CocoCay?","It is Royal Caribbean's private island in the Berry Islands, Bahamas, about 55 miles northwest of Nassau and roughly 140 miles from Miami and Fort Lauderdale. It was formerly called Little Stirrup Cay."),
  ("Is Perfect Day at CocoCay free?","Getting on the island is included in your cruise fare, and so are beach chairs, Oasis Lagoon, Splashaway Bay and a barbecue lunch. Thrill Waterpark, the zip line, the balloon, Coco Beach Club and cabanas cost extra."),
  ("How tall is Daredevil's Peak?","Daredevil's Peak is a 135-foot slide tower at Thrill Waterpark, described as the tallest waterslide in North America. Riders need to be at least 48 inches tall."),
  ("Which ships go to Perfect Day at CocoCay?","Many Royal Caribbean ships stop here, including Icon of the Seas, Star of the Seas, Utopia of the Seas and Wonder of the Seas."),
  ("Do I need to book anything before the cruise?","Not for the beaches. Thrill Waterpark passes, cabanas and Coco Beach Club can sell out, so it is smart to book them before you sail."),
  ("What should I bring?","Sunscreen, a hat, sunglasses, swimwear and your SeaPass card. You can take a towel from your cabin and swap it for a dry one on the island.")],
 related=_rrel("cruises/perfect-day-at-cococay-guide", _RX_EXTRA)))

# =====================================================================
# 2. Utopia of the Seas from Port Canaveral
# =====================================================================
_ut_body = (
 '<h2>Utopia of the Seas: the short version</h2>'
 '<p class="big">Utopia of the Seas is a giant party ship built for short getaways, with three- and four-night Bahamas cruises from Port Canaveral near Orlando.</p>'
 '<p>The ship is an Oasis-class vessel of about 237,000 gross tons with room for 5,668 guests and 2,830 cabins. Short sailings visit Nassau and Perfect Day at CocoCay, and every Utopia sailing includes the private island. Because the cruises are short, it is a popular add-on to an Orlando vacation.</p>'
 + rf("ut-aerial","Aerial view of Utopia of the Seas from behind with a colorful aft pool deck","Utopia of the Seas from above.")
 + mfacts([("About 237,000","gross tons"),("5,668","guests"),("3-4","nights"),("8","neighborhoods")])
 + '<h2>Where Utopia sails</h2>'
 '<p>Utopia sails from Port Canaveral, about an hour from Orlando. The regular sailings are three-night and four-night Bahamas and Perfect Day cruises, and Royal Caribbean lists them into 2027. Earlier schedules also had a three-night Perfect Day Getaway and a four-night Western Caribbean trip with Cozumel, so ask me what is on sale for your dates.</p>'
 + mtip("Orlando trip?","Port Canaveral is about an hour from Orlando. Utopia is a good fit for a long weekend after a park week. See <a href=\"/cruises/port-canaveral-vs-miami/\">Port Canaveral vs Miami</a>.")
 + '<h2>The Ultimate Abyss</h2>'
 '<p>The headline slide is the <strong>Ultimate Abyss</strong>, a ten-story dry slide about 259 feet long and described as the longest at sea. You enter through the mouth of a giant anglerfish tower and race down inside see-through tubes.</p>'
 + rduo(("ut-abyss","Two guests climbing the stairs into the Ultimate Abyss slide tower shaped like an anglerfish","The Ultimate Abyss tower."),("ut-shaved-ice","A couple with shaved ice beside the giant anglerfish slide on Utopia of the Seas","A shaved-ice break by the Abyss."))
 + '<h2>Splashaway Bay and the aft pool</h2>'
 '<p><strong>Splashaway Bay</strong> is an interactive splash area for toddlers and small children in the Pool and Sports Zone, with bright pink slides. The aft pool area, by the Lime &amp; Coconut bar, is where the party happens, with the ship\'s four main pools, eight whirlpools and an adults-only Solarium elsewhere on board.</p>'
 + rduo(("ut-splashaway1","A child sliding down a bright pink water slide at Splashaway Bay on Utopia of the Seas","Splashaway Bay."),("ut-splashaway2","A father and child at Splashaway Bay with water spraying from a pink slide","Splash time for small kids."))
 + rf("ut-aft-pool","Guests wading in the pool beside the Lime and Coconut bar on Utopia of the Seas","The pool by Lime &amp; Coconut.")
 + '<h2>Eating and drinking</h2>'
 '<p>The ship has more than 20 places to eat and 23 bars. We cover them in a separate guide: <a href="/cruises/utopia-of-the-seas-restaurants-and-bars/">Utopia of the Seas restaurants and bars</a>.</p>'
 + '<h2>Cabins</h2>'
 '<p>Utopia has inside, ocean-view and balcony cabins, plus virtual balconies (inside cabins with a screen showing the view outside) and balconies that face the Boardwalk or Central Park. Suite guests get the Suite Neighborhood, the first on an Oasis-class ship, with its own restaurant and lounge.</p>'
 + '<h2>How much does a Utopia cruise cost?</h2>'
 '<p>When the ship launched in 2024, The Points Guy listed these starting fares per person:</p>'
 '<table class="cf-zones"><tr><th>Sailing</th><th>Inside</th><th>Balcony</th></tr>'
 '<tr><td>3-night Bahamas &amp; Perfect Day</td><td>From $595</td><td>From $702</td></tr>'
 '<tr><td>4-night Bahamas &amp; Perfect Day</td><td>From $632</td><td>From $782</td></tr>'
 '<tr><td>4-night Western Caribbean</td><td>From $865</td><td>From $945</td></tr></table>'
 '<p>Those were launch-era prices. Fares today depend on the date, so ask me for a quote. Add gratuities, drinks, Wi-Fi and specialty dining.</p>'
 '<h2>Who should book Utopia of the Seas</h2>'
 '<p>Pick Utopia for a short, high-energy trip with friends or family, or to try Royal Caribbean before a longer cruise. Skip it if you want a slow, quiet vacation. Tell me your dates and I will compare it with Icon and Star.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/utopia-of-the-seas-from-port-canaveral", crumb="Utopia of the Seas from Port Canaveral",
 title="Utopia of the Seas Cruise From Port Canaveral: 3 and 4 Nights | Wonderlocity",
 desc="Utopia of the Seas from Port Canaveral near Orlando: 3 and 4 night Bahamas cruises with Perfect Day at CocoCay, the Ultimate Abyss slide, Splashaway Bay and fares from about $595.",
 hero="ut-aerial", hero_pos="50% 50%", hero_pos_m="50% 50%",
 kicker="Royal Caribbean &middot; Port Canaveral, Florida", h1="Utopia of the Seas from Port Canaveral",
 short="Utopia of the Seas",
 stats=[("About 237,000","gross tons"),("5,668","guests"),("3-4","nights"),("Abyss","10-story slide")],
 lede="A big party ship for a long weekend. Here is where Utopia sails from Port Canaveral, what is on board and what the first fares looked like.",
 pills=['Fares <b>from about $595</b> per person','<b>3 and 4 nights</b>','Perfect Day at CocoCay'],
 scores=[("Family fun",5,"Splashaway Bay, Ultimate Abyss, pool decks"),("Short getaway",5,"3 and 4 night Bahamas sailings"),("Dining variety",4,"20+ venues, with extra-fee specialty spots"),("Nightlife &amp; bars",5,"23 bars, including Pesky Parrot and Lime &amp; Coconut"),("Orlando trips",5,"Port Canaveral is near Orlando"),("Quiet time",3,"Adults-only Solarium helps")],
 body_html=_ut_body,
 price="$595", price_note="Inside cabin, 3-night Bahamas and Perfect Day, as listed at launch in 2024 by The Points Guy. Balcony from about $702.",
 side=[("Ship","Utopia of the Seas"),("Homeport","Port Canaveral (Orlando)"),("Length","3 or 4 nights"),("Goes to","Nassau and Perfect Day at CocoCay"),("Private island","Perfect Day at CocoCay")],
 alt_h="Combining Orlando and a cruise?", alt_p="I can plan the park days, the hotel and the cruise as one trip.",
 jump="See itineraries", itin_h="Utopia of the Seas itineraries", itin_sub="Short Bahamas sailings from Port Canaveral. Ask me for dates and prices.",
 cards=[("3","nights","ut-aerial","Bahamas &amp; Perfect Day",["Nassau","Perfect Day at CocoCay"],"A long-weekend cruise with a beach day on Royal Caribbean's private island.","Check live dates and ports"),
        ("4","nights","ut-aft-pool","Bahamas &amp; Perfect Day",["Bahamas","Perfect Day at CocoCay"],"One more night than the weekend version, with the same private-island day.","Check live dates and ports"),
        ("4","nights","ut-splashaway2","Western Caribbean",["Cozumel","At sea"],"A four-night option that has included Cozumel, Mexico, in earlier schedules.","Availability changes, ask me")],
 mosaic=[("ut-aerial","w2","Utopia of the Seas from above"),("ut-abyss","h2","The Ultimate Abyss slide tower"),("ut-splashaway1","","Splashaway Bay"),("ut-aft-pool","w2","The pool by Lime and Coconut"),("ut-shaved-ice","","Shaved ice by the Abyss"),
         ("ut-pesky-parrot","w2","The Pesky Parrot bar"),("ut-hibachi","h2","Hibachi at Izumi"),("ut-giovannis","","Dinner on the Giovanni's balcony"),("ut-lime-coconut","w2","The Lime and Coconut bar"),("ut-splashaway2","","Splashaway Bay slides")],
 credit=_RX_CREDIT,
 faqs=[("Where does Utopia of the Seas sail from?","Utopia of the Seas sails from Port Canaveral, Florida, about an hour from Orlando, on short Bahamas cruises."),
  ("How long are Utopia of the Seas cruises?","The regular sailings are three and four nights, with Bahamas and Perfect Day itineraries listed into 2027. Earlier schedules also had a four-night Western Caribbean trip with Cozumel."),
  ("How much does a Utopia of the Seas cruise cost?","When the ship launched in 2024, The Points Guy listed three-night Bahamas and Perfect Day fares from about $595 per person for an inside cabin and $702 for a balcony. Four-night fares started around $632 and $782. Today's prices depend on the date."),
  ("What is the Ultimate Abyss?","It is a ten-story dry slide about 259 feet long, described as the longest at sea, with see-through racing windows, set in a giant anglerfish tower."),
  ("Is Utopia of the Seas good for kids?","Yes. Splashaway Bay is made for toddlers and small kids, and there are bigger slides, pools and a Youth Zone. Check age and height rules for each activity."),
  ("Does Utopia go to Perfect Day at CocoCay?","Yes. Every Utopia of the Seas sailing includes Perfect Day at CocoCay, Royal Caribbean's private island in the Bahamas.")],
 related=_rrel("cruises/utopia-of-the-seas-from-port-canaveral", _RX_EXTRA)))

# =====================================================================
# 3. Utopia of the Seas restaurants and bars
# =====================================================================
_ur_body = (
 '<h2>Eating and drinking on Utopia of the Seas</h2>'
 '<p class="big">Utopia of the Seas has more than 20 places to eat and 23 bars, from free poolside food to a teppanyaki table and a tasting menu.</p>'
 '<p>Prices below are from The Points Guy at the ship\'s 2024 launch and may have changed, so confirm before you book.</p>'
 + rf("ut-giovannis","A couple having dinner on the balcony dining area of Giovanni's overlooking a purple lit atrium on Utopia of the Seas","Dinner on the Giovanni's balcony.")
 + '<h2>Giovanni\'s balcony</h2>'
 '<p>Giovanni\'s Italian Kitchen &amp; Wine Bar is on two floors and added the first outdoor balcony dining space on the ship, with a terrace over the Boardwalk. Dinner was listed at $54.99 per person, or $14.99 for ages 3 to 12, with kids 3 and under free. Sea-day lunch was $24.99.</p>'
 + '<h2>Izumi: hibachi and omakase</h2>'
 '<p>Izumi Hibachi &amp; Sushi in Central Park is the largest Izumi in the fleet, with six teppanyaki tables and a casual window for Japanese street food. Hibachi was listed at $64.99 per person. An eight-course omakase-inspired private dining experience for up to six guests was $129.99 per person, and sushi is ordered a la carte.</p>'
 + rduo(("ut-hibachi","Guests seated around a teppanyaki table at Izumi Hibachi on Utopia of the Seas","Hibachi at Izumi."),("ut-omakase","A plated sushi dish being picked up with chopsticks at Izumi on Utopia of the Seas","Sushi at Izumi."))
 + '<h2>Pesky Parrot</h2>'
 '<p>Pesky Parrot is a Caribbean-themed bar on Deck 5, the first in the fleet. It serves fruit-based cocktails made with rum, tequila or gin, and it replaced the Bionic Bar on the Royal Promenade.</p>'
 + rf("ut-pesky-parrot","Guests chatting at the colorful Pesky Parrot bar on Utopia of the Seas","The Pesky Parrot bar.")
 + '<h2>Lime &amp; Coconut</h2>'
 '<p>Lime &amp; Coconut is the pool-deck bar, expanded to three decks high on the top deck midship. Cocktails were listed at about $14. A free poolside food truck called The Spare Tire on Deck 15 serves casual food at no extra charge.</p>'
 + rduo(("ut-lime-coconut","The Lime and Coconut bar with colorful striped decor and guests relaxing on Utopia of the Seas","The Lime &amp; Coconut bar."),("ut-shaved-ice","A couple enjoying shaved ice next to the anglerfish slide on Utopia of the Seas","Shaved ice on the top deck."))
 + '<h2>More to know</h2>'
 '<table class="cf-zones"><tr><th>Venue</th><th>What it is</th><th>Cost at launch</th></tr>'
 '<tr><td>Giovanni\'s</td><td>Italian dinner and wine bar</td><td>$54.99 dinner, $24.99 sea-day lunch</td></tr>'
 '<tr><td>Izumi Hibachi</td><td>Teppanyaki tables</td><td>$64.99 per person</td></tr>'
 '<tr><td>Izumi Omakase</td><td>Eight-course private dining</td><td>$129.99 per person</td></tr>'
 '<tr><td>Royal Railway</td><td>Multi-course dining that starts on a station platform</td><td>Extra cost, ask me</td></tr>'
 '<tr><td>The Spare Tire</td><td>Poolside food truck</td><td>Free</td></tr></table>'
 '<h2>How to plan the food on Utopia</h2>'
 '<p>The main dining room, the buffet and several casual spots are included. Specialty dining and bar drinks are extra, so if you plan to try Izumi or Giovanni\'s, book them before you sail. Ship overview: <a href="/cruises/utopia-of-the-seas-from-port-canaveral/">Utopia of the Seas from Port Canaveral</a>.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/utopia-of-the-seas-restaurants-and-bars", crumb="Utopia of the Seas restaurants and bars",
 title="Utopia of the Seas Restaurants and Bars: Izumi, Giovanni's, Pesky Parrot | Wonderlocity",
 desc="Utopia of the Seas restaurants and bars: Giovanni's balcony dinner, Izumi hibachi and omakase, Pesky Parrot, Lime and Coconut and free poolside food, with launch prices.",
 hero="ut-hibachi", hero_pos="50% 55%", hero_pos_m="50% 55%",
 kicker="Royal Caribbean &middot; Utopia of the Seas", h1="Utopia of the Seas restaurants and bars",
 short="Utopia dining",
 stats=[("20+","places to eat"),("23","bars"),("$64.99","Izumi hibachi"),("$54.99","Giovanni's dinner")],
 lede="Where to eat and drink on Utopia of the Seas, what costs extra and what is free. Prices are from the ship's launch and can change.",
 pills=['<b>20+</b> dining options','<b>23</b> bars','Free poolside food'],
 body_html=_ur_body,
 price="$595", price_label="Utopia cruises from",
 price_note="Inside cabin, 3-night Bahamas and Perfect Day, as listed at launch in 2024. Specialty dining and drinks cost extra.",
 side=[("Ship","Utopia of the Seas"),("Homeport","Port Canaveral"),("Dining","20+ venues"),("Bars","23"),("Free","The Spare Tire food truck")],
 alt_h="Want a dining plan?", alt_p="I can tell you which venues to prebook for your sailing.",
 jump="See itineraries",
 mosaic=[("ut-giovannis","h2","Dinner on the Giovanni's balcony"),("ut-hibachi","w2","Hibachi at Izumi"),("ut-omakase","","Sushi at Izumi"),("ut-pesky-parrot","w2","The Pesky Parrot bar"),("ut-lime-coconut","","The Lime and Coconut bar"),
         ("ut-shaved-ice","w2","Shaved ice on the top deck"),("ut-aft-pool","h2","The pool by Lime and Coconut"),("ut-abyss","","The Ultimate Abyss"),("ut-aerial","w2","Utopia of the Seas from above"),("ut-splashaway1","","Splashaway Bay")],
 credit=_RX_CREDIT,
 faqs=[("How much is Giovanni's on Utopia of the Seas?","At launch in 2024, Giovanni's dinner was listed at $54.99 per person, $14.99 for ages 3 to 12, with kids 3 and under free. Sea-day lunch was $24.99."),
  ("How much is Izumi on Utopia of the Seas?","Izumi hibachi was listed at $64.99 per person at launch. An eight-course omakase-style private dining experience for up to six guests was $129.99 per person. Sushi is a la carte."),
  ("What is Pesky Parrot?","Pesky Parrot is a Caribbean-themed bar on Deck 5, the first in the Royal Caribbean fleet, serving fruit-based drinks made with rum, tequila or gin."),
  ("Is there free food by the pool?","Yes. The Spare Tire is a free poolside food truck on Deck 15, and the main dining room and buffet are included in the fare."),
  ("What is Lime &amp; Coconut?","Lime &amp; Coconut is the Caribbean-themed pool-deck bar on Utopia of the Seas, three decks high midship on the top deck, with cocktails listed at about $14 at launch.")],
 related=_rrel("cruises/utopia-of-the-seas-restaurants-and-bars", _RX_EXTRA)))

# =====================================================================
# 4. Royal Caribbean Alaska cruises 2027
# =====================================================================
_ak_body = (
 '<h2>Royal Caribbean Alaska 2027: the short version</h2>'
 '<p class="big">In summer 2027 Royal Caribbean sends four ships to Alaska on seven-night sailings from Seattle, Vancouver and Seward.</p>'
 '<p>The ships are Voyager of the Seas, Quantum of the Seas, Serenade of the Seas and Anthem of the Seas, and together they can carry over 13,600 guests to Alaska each week. Bookings opened to the public in October 2025, so cabins and the best dates go early.</p>'
 + rf("ak-rhapsody","A Royal Caribbean ship cruising on calm blue water in Alaska","A Royal Caribbean ship cruising in Alaska.")
 + mfacts([("4","ships"),("3","homeports"),("7","nights")])
 + '<h2>Which ship and which port?</h2>'
 '<table class="cf-zones"><tr><th>Ship</th><th>From</th><th>Route</th></tr>'
 '<tr><td>Voyager of the Seas</td><td>Seattle, round trip</td><td>Juneau and Skagway, with scenic cruising in Endicott Arm and to Dawes Glacier.</td></tr>'
 '<tr><td>Quantum of the Seas</td><td>Seattle, round trip</td><td>Sitka, Juneau and Skagway.</td></tr>'
 '<tr><td>Anthem of the Seas</td><td>Vancouver or Seward, one way</td><td>Skagway, Sitka and Ketchikan, with views of Hubbard Glacier.</td></tr>'
 '<tr><td>Serenade of the Seas</td><td>Vancouver, round trip</td><td>Sitka, Icy Strait Point and Ketchikan along the Inside Passage.</td></tr></table>'
 '<p>Seattle round trips are easy for travelers who live on the West Coast or want to fly into a big airport. Seward and Vancouver one-way sailings pair well with a land trip.</p>'
 + rduo(("ak-seattle","A Royal Caribbean ship passing the Seattle skyline and Space Needle at sunset","Leaving Seattle."),("ak-skagway","A Royal Caribbean ship docked at the port of Skagway beneath forested mountains","In port at Skagway."))
 + '<h2>Glaciers and scenic cruising</h2>'
 '<p>Hubbard Glacier is in the Yakutat Bay area. It is about 76 miles long, and its ice has been advancing for roughly a century. Royal Caribbean lists Hubbard Glacier views on the Anthem sailings. The Voyager sailings from Seattle include scenic time in Endicott Arm and Dawes Glacier instead, so pick the ship by the glacier you want to see.</p>'
 + rtrio(("ak-hubbard13","A cruise ship in icy water near Hubbard Glacier","Hubbard Glacier waters."),("ak-hubbard23","A ship sailing among small icebergs in front of Hubbard Glacier","Among the icebergs."),("ak-hubbard24","A Royal Caribbean ship in front of the Hubbard Glacier and snowy mountains","Ship and glacier."))
 + '<h2>On board in Alaska</h2>'
 '<p>Each ship has its own mood. Quantum has the North Star viewing capsule that lifts guests high above the deck, plus laser tag and an escape room. Voyager has an adults-only Solarium and ice skating. Serenade is the smallest of the four, with the Schooner Bar and Giovanni\'s Table.</p>'
 + rf("ak-northstar","The North Star viewing capsule rising above the deck of a Royal Caribbean ship in front of an Alaskan glacier","The North Star capsule, a feature of Quantum-class ships.")
 + '<h2>Juneau</h2>'
 '<p>Juneau is the Alaska capital, set between mountains and the water. Both Voyager and Quantum visit it on their Seattle round trips.</p>'
 + rf("ak-juneau","Sunset over the mountains and harbor of Juneau with a cruise ship at the pier","Juneau at sunset.")
 + '<h2>Cruisetours</h2>'
 '<p>For a longer trip, Royal Caribbean offers cruisetours that add land time. Anthem\'s Seward and Vancouver sailings can be combined with Denali National Park and glass-domed rail cars. Ask me which options your date allows.</p>'
 + '<h2>How much does an Alaska cruise cost?</h2>'
 '<p>One listing for a seven-night Alaska Experience cruise on Voyager of the Seas from Seattle showed fares from <strong>$568</strong> per person, taxes and fees included (the sailing date was not shown). Prices vary by month and cabin type, and a balcony is worth considering in Alaska for the views.</p>'
 '<h2>Who should book Royal Caribbean Alaska</h2>'
 '<p>Pick Seattle if you want a simple round trip. Pick Vancouver or Seward if you want to add a land tour. Pick Anthem for Hubbard Glacier views, and Voyager for Endicott Arm and Dawes Glacier. Tell me your month, your budget and who is traveling, and I will price the options.</p>'
 + _RX_NOTE)

rx_page(dict(
 slug="cruises/royal-caribbean-alaska-cruises-2027", crumb="Royal Caribbean Alaska 2027",
 title="Royal Caribbean Alaska Cruises 2027: Ships, Ports, Hubbard Glacier | Wonderlocity",
 desc="Royal Caribbean Alaska cruises in summer 2027: Voyager and Quantum from Seattle, Anthem from Vancouver and Seward, Serenade from Vancouver. Routes, glaciers, fares from $568.",
 hero="ak-hubbard-fleet", hero_pos="50% 50%", hero_pos_m="50% 50%",
 kicker="Royal Caribbean &middot; Alaska 2027", h1="Royal Caribbean Alaska cruises 2027",
 short="Royal Caribbean Alaska",
 stats=[("4","ships"),("3","homeports"),("7","nights"),("$568","fares from")],
 lede="Four ships, three homeports and seven-night sailings through the Inside Passage. See which ship goes where, how Hubbard Glacier fits in and what a fare looks like.",
 pills=['Fares <b>from $568</b> per person','<b>7 nights</b>','Seattle, Vancouver, Seward'],
 body_html=_ak_body,
 price="$568", price_note="One listing for a 7-night Alaska Experience on Voyager of the Seas from Seattle, taxes and fees included, sailing date not shown. Ask for your month.",
 side=[("Ships","Voyager, Quantum, Anthem, Serenade"),("Ports","Seattle, Vancouver, Seward"),("Length","7 nights"),("Glaciers","Hubbard, Endicott Arm, Dawes"),("Season","Summer 2027")],
 alt_h="Planning Alaska?", alt_p="Tell me your month and budget, and I will pick the ship and cabin.",
 jump="See routes", itin_h="Royal Caribbean Alaska routes for 2027", itin_sub="Four ships, seven nights each. Ask me for exact dates and fares.",
 cards=[("7","nights","ak-seattle","Voyager of the Seas, Seattle",["Juneau","Skagway","Endicott Arm","Dawes Glacier"],"A round trip from Seattle with scenic glacier cruising.","Summer 2027, ask for dates"),
        ("7","nights","ak-northstar","Quantum of the Seas, Seattle",["Sitka","Juneau","Skagway"],"A round trip from Seattle on the ship with the North Star capsule.","Summer 2027, ask for dates"),
        ("7","nights","ak-hubbard-fleet","Anthem, Vancouver or Seward",["Skagway","Sitka","Ketchikan","Hubbard Glacier views"],"A one-way route that is easy to pair with a land trip.","Summer 2027, ask for dates"),
        ("7","nights","ak-rhapsody","Serenade, Vancouver",["Sitka","Icy Strait Point","Ketchikan"],"A round trip from Vancouver along the Inside Passage.","Summer 2027, ask for dates")],
 mosaic=[("ak-hubbard-fleet","w2","A ship in front of Hubbard Glacier"),("ak-hubbard24","h2","Hubbard Glacier with a Royal Caribbean ship"),("ak-skagway","","A ship docked at Skagway"),("ak-seattle","w2","A ship passing the Seattle skyline"),("ak-juneau","","Juneau at sunset"),
         ("ak-hubbard13","w2","Hubbard Glacier waters"),("ak-hubbard-ice","h2","A ship near the glacier ice"),("ak-northstar","","The North Star viewing capsule"),("ak-rhapsody","w2","A Royal Caribbean ship at sea in Alaska"),("ak-hubbard23","","A ship among small icebergs")],
 credit=_RX_CREDIT,
 faqs=[("Which Royal Caribbean ships sail to Alaska in 2027?","Voyager of the Seas, Quantum of the Seas, Serenade of the Seas and Anthem of the Seas, on seven-night sailings from Seattle, Vancouver and Seward."),
  ("Which Royal Caribbean Alaska cruise goes to Hubbard Glacier?","Royal Caribbean lists Hubbard Glacier views on the Anthem of the Seas sailings between Vancouver and Seward. The Voyager sailings from Seattle include Endicott Arm and Dawes Glacier."),
  ("How much does a Royal Caribbean Alaska cruise cost?","One listing for a seven-night Alaska Experience cruise on Voyager of the Seas from Seattle showed fares from $568 per person, taxes and fees included. Prices vary by month and cabin."),
  ("Which ships sail from Seattle?","Voyager of the Seas and Quantum of the Seas sail round trip from Seattle in the 2027 season."),
  ("Can I add a land tour?","Royal Caribbean offers cruisetours with land time. Anthem's Seward and Vancouver sailings can be paired with Denali National Park and glass-domed rail cars. Ask which options fit your date."),
  ("When does the Alaska season run?","The 2027 season runs through the summer. Ask me for the exact first and last sailing dates for each ship.")],
 related=_rrel("cruises/royal-caribbean-alaska-cruises-2027", _RX_EXTRA)))
