# Mexico destination articles (exec'd from build.py after cel2_articles.py)
# Photos are free Unsplash images, loaded by URL through img_url (same method as the other guides).
_UB = "https://images.unsplash.com/photo-%s?fm=jpg&q=80&fit=crop"
REAL_IMAGES.update({
    "mx-cancun-aerial": _UB % "1630252421399-ddde79af47b3",
    "mx-cancun-kite":   _UB % "1642789171576-0a9a23aba1be",
    "mx-isla":          _UB % "1752508653441-fbaf5f5ac8b0",
    "mx-tulum-beach":   _UB % "1610565094701-ddfce4af14b5",
    "mx-tulum-ruins":   _UB % "1709069197630-ab08b5fa0e27",
    "mx-cenote":        _UB % "1532449637670-ba23a300b8ff",
    "mx-chichen":       _UB % "1768131816003-c67d61ecc448",
    "mx-cabo":          _UB % "1728330206097-badb4a075419",
    "mx-playa":         _UB % "1640617547924-a7effcfec775",
})

_MX_CR = [("Home","/"),("Travel guides","/guides/")]
_MX_REL_ALL = [
    ("Mexico hub","/destinations/mexico/"),
    ("Where to go in Mexico the first time","/guides/where-to-go-in-mexico-first-time/"),
    ("Cancun vs Playa del Carmen vs Tulum","/guides/cancun-vs-playa-del-carmen-vs-tulum/"),
    ("Best time to visit Cancun and the Riviera Maya","/guides/best-time-to-visit-cancun-riviera-maya/"),
    ("Best beaches in Mexico","/guides/best-beaches-in-mexico/"),
    ("Cancun vs Riviera Maya cost","/guides/cancun-travel-cost/"),
    ("Cancun vs Punta Cana vs Nassau","/guides/cancun-vs-punta-cana-vs-nassau/"),
    ("All-inclusive Caribbean cost","/guides/all-inclusive-caribbean-cost/"),
]
def _mxrel(slug, n=6):
    me = "/guides/"+slug+"/"
    return [x for x in _MX_REL_ALL if x[1] != me][:n]

# ---------------------------------------------------------------------------
# 1. Where to go in Mexico for the first time
# ---------------------------------------------------------------------------
rich_page("guides/where-to-go-in-mexico-first-time/index.html","https://wonderlocity.com/guides/where-to-go-in-mexico-first-time/",
 _MX_CR+[("Where to go in Mexico",None)],"Where to Go in Mexico for the First Time","mx-cancun-aerial",
 "Where to Go in Mexico for the First Time: Beach Areas Compared | Wonderlocity",
 "First trip to Mexico? Compare Cancun, Playa del Carmen, Tulum, Los Cabos and the islands by vibe, cost and who each one suits, with a week from about $1,400 per person.",
 "For a first trip to Mexico, most people should pick Cancun or the Riviera Maya (Playa del Carmen and Tulum): one airport, a huge choice of all-inclusive resorts and a week that runs about $1,400 to $3,200 per person. Los Cabos fits couples who want desert and whale watching, and Isla Mujeres and Cozumel fit slower island days.",
 "{{FACTS|Best for a first visit=Cancun or Playa del Carmen;Typical all-inclusive week=$1,400 - $3,200 per person;Main airport=Cancun (CUN);Transfer to resort=20 to 90 minutes;Best months=December to April;You need=A valid US passport}}"
 "<p>Mexico is not one beach, it is several very different coasts. Picking the right one matters more than picking the right hotel. Here are the six places first-timers ask about, in the order I would look at them.</p>"
 "<h2>Cancun: the easy first choice</h2>"
 "<p>Cancun is the one most first-timers should start with. Its long Hotel Zone has a wide strip of beach, dozens of all-inclusive resorts at every price, and nightlife if you want it. The airport is close, so a transfer is only 20 to 30 minutes, which is a big deal after a full travel day or with small kids. Budget resorts are easiest to find here, and so are adults-only options. Downsides: it is busy, and the Hotel Zone is not very walkable to local life.</p>"
 "{{FIG|mx-cancun-kite|A quiet stretch of Cancun beach with a kite flying over the sand}}"
 "<h2>Playa del Carmen: walkable and lively</h2>"
 "<p>About 45 minutes south of the airport, Playa del Carmen is a real town you can walk around. Fifth Avenue (Quinta Avenida) is a pedestrian street of shops, restaurants and bars, and the ferry to Cozumel leaves from here. Most big all-inclusives sit just outside town in the area called Playacar, or further south along the coast. It suits couples, friends and families who like to leave the resort for dinner. Seaweed is the main drawback in summer.</p>"
 "{{FIG|mx-playa|A palm-lined beach in Playa del Carmen at dusk with lights strung along the sand}}"
 "<h2>Tulum: ruins, cenotes and a boutique feel</h2>"
 "<p>Tulum is smaller, prettier and more expensive per night than Cancun. The ruins sit on a cliff over the sea, the beach road is lined with boutique hotels, and some of the best cenotes are close by. It is not the place for big family resorts or classic all-inclusive value, and the drive from the airport is about 90 minutes. It suits couples and travelers who care about atmosphere over pool slides.</p>"
 "<h2>Los Cabos: desert, ocean and whale watching</h2>"
 "<p>Los Cabos sits at the tip of Baja California, where the desert meets the Pacific and the Sea of Cortez. You come for the famous rock arch, boat trips, sport fishing and, from roughly December to April, whale watching. Swimming is easier at some beaches than others, because the Pacific side has strong currents. It suits couples and adults who want something different from the Caribbean, but it is a longer flight from the East Coast.</p>"
 "{{FIG|mx-cabo|Small boats near the rock arch at Cabo San Lucas}}"
 "<h2>Isla Mujeres and Cozumel: island days</h2>"
 "<p>Isla Mujeres is a short ferry from Cancun and has calm, shallow water, golf-cart rides and a relaxed town. Cozumel is a larger island, popular for snorkeling and diving and a frequent cruise stop. Most first-timers visit them as day trips from Cancun or Playa del Carmen, but both have hotels if you want a quieter base.</p>"
 "{{FIG|mx-isla|Swimmers and sunbathers in turquoise water on Isla Mujeres}}"
 "<h2>Puerto Vallarta: a different Mexico</h2>"
 "<p>Puerto Vallarta, on the Pacific side, has a cobblestone old town, mountains behind the bay and a big resort scene. It is a lovely trip for some travelers, but the state of Jalisco carries a higher US travel advisory level than Quintana Roo, so read the current advisory and talk to me before you book.</p>"
 "<h2>Side by side</h2>"
 "<table class='costtable'>"
 "<tr><td>Cancun</td><td>Best value, short transfer, big resorts</td></tr>"
 "<tr><td>Playa del Carmen</td><td>Walkable town, Fifth Avenue, ferry to Cozumel</td></tr>"
 "<tr><td>Tulum</td><td>Ruins, cenotes, boutique hotels, higher prices</td></tr>"
 "<tr><td>Los Cabos</td><td>Desert and sea, whale watching, longer flight</td></tr>"
 "<tr><td>Isla Mujeres and Cozumel</td><td>Calm water, snorkeling, day trips</td></tr></table>"
 "<h2>Which one for which trip</h2>"
 "<ul><li><strong>First time, want it simple:</strong> Cancun Hotel Zone.</li>"
 "<li><strong>Families with kids:</strong> Cancun or Playa del Carmen, at a resort with a water park or kids club.</li>"
 "<li><strong>Honeymoon:</strong> an adults-only resort in Playa del Carmen or Tulum, or Los Cabos.</li>"
 "<li><strong>Friends or group trip:</strong> Cancun or Playa del Carmen.</li>"
 "<li><strong>History and nature:</strong> Tulum, with a day at Chichen Itza and a cenote.</li></ul>"
 "<h2>Is Mexico safe for tourists?</h2>"
 "<p>The US State Department lists Mexico overall, Quintana Roo (Cancun, Playa del Carmen, Tulum, Cozumel) and Baja California Sur (Los Cabos) at Level 2, \"exercise increased caution\", as of its latest update we checked in November 2026. Advisory levels change, so look at the current one on travel.state.gov before you book. Millions of visitors stay in the resort areas every year without trouble. Use the same common sense you would anywhere: stick to licensed taxis and ride-hailing from known stands, do not leave drinks unattended, and keep valuables in the room safe.</p>"
 "{{TIP|How I can help|Tell me your dates, your group and your budget, and I will compare two or three resorts side by side so you are not guessing from photo galleries.}}",
 [("Which part of Mexico is best for a first-time visitor?","Most first-timers do best in Cancun or Playa del Carmen. Both share one airport, have the widest choice of all-inclusive resorts and are easy to reach from the US."),
  ("How much does a week in Mexico cost?","An all-inclusive week in Cancun or the Riviera Maya runs about $1,400 to $3,200 per person with flights from the US, depending on resort tier and travel week."),
  ("Do I need a passport for Mexico?","Yes. US citizens flying to Mexico need a valid passport. Check that it is valid for the dates the airline and Mexico require."),
  ("Is Tulum good for families?","It can work for a day trip to the ruins and cenotes, but Tulum has few large family resorts. Cancun and Playa del Carmen are easier with kids.")],
 [article_node("Where to go in Mexico for the first time","Cancun, Playa del Carmen, Tulum, Los Cabos and the islands compared by vibe, cost and who they suit.","https://wonderlocity.com/guides/where-to-go-in-mexico-first-time/")],
 _mxrel("where-to-go-in-mexico-first-time"),"")

# ---------------------------------------------------------------------------
# 2. Cancun vs Playa del Carmen vs Tulum
# ---------------------------------------------------------------------------
rich_page("guides/cancun-vs-playa-del-carmen-vs-tulum/index.html","https://wonderlocity.com/guides/cancun-vs-playa-del-carmen-vs-tulum/",
 _MX_CR+[("Cancun vs Playa del Carmen vs Tulum",None)],"Cancun vs Playa del Carmen vs Tulum: Which One Is for You","mx-tulum-ruins",
 "Cancun vs Playa del Carmen vs Tulum: Which to Choose | Wonderlocity",
 "Cancun, Playa del Carmen or Tulum? Compare beaches, resorts, nightlife, transfer time and price for couples, families and groups before you book.",
 "Choose Cancun for the best resort value and the shortest transfer, Playa del Carmen for a walkable town with lively evenings, and Tulum for ruins, cenotes and a boutique, couples-style stay, since a week in any of the three costs roughly $1,400 to $3,200 per person all-inclusive, with Tulum often at the higher end.",
 "{{FACTS|Shortest transfer=Cancun, 20 to 30 min;Walkable town=Playa del Carmen;Ruins and cenotes=Tulum;Biggest family resorts=Cancun and Playa;Week from=$1,400 pp, all-inclusive;Seaweed in summer=All three can be affected}}"
 "<p>These three share a coastline, so the water looks similar. What changes is the pace, the kind of hotel and how long you spend in a car. If you already compared Cancun with the Riviera Maya as a whole, see our <a href=\"/guides/cancun-travel-cost/\">Cancun vs Riviera Maya cost guide</a>. This page splits the Riviera Maya into its two best-known stops.</p>"
 "<h2>Cancun in one paragraph</h2>"
 "<p>A long strip of beach hotels, a lagoon on the other side, a big airport nearby. You get the widest range of prices, the most resorts with water parks and kids clubs, and the most nightlife. It is the practical choice and the best value if you want to spend more time at the resort than on the road.</p>"
 "{{FIG|mx-cancun-aerial|Aerial view of beachgoers on the white sand of Cancun}}"
 "<h2>Playa del Carmen in one paragraph</h2>"
 "<p>A beach town of shops, taco stands, bars and a pedestrian Fifth Avenue, with big resorts in Playacar just next door and more all-inclusives down the coast. It is about 45 minutes from the airport. You can eat out every night without a car, and the ferry to Cozumel is a short walk away.</p>"
 "<h2>Tulum in one paragraph</h2>"
 "<p>Smaller and quieter, with jungle behind the beach, ruins on the cliff and cenotes within a short drive. Hotels are mostly boutique rather than large all-inclusive, and the road from the airport takes about 90 minutes. It is the most photogenic of the three and often the most expensive per night.</p>"
 "{{FIG|mx-tulum-beach|Palm trees over white sand near the Tulum ruins}}"
 "<h2>Head to head</h2>"
 "<table class='costtable'>"
 "<tr><td>Airport transfer</td><td>Cancun 20-30 min, Playa about 45 min, Tulum about 90 min</td></tr>"
 "<tr><td>Beach</td><td>Cancun wide and busy, Playa mixed, Tulum most scenic</td></tr>"
 "<tr><td>Nightlife</td><td>Cancun big clubs, Playa bars and music, Tulum low-key</td></tr>"
 "<tr><td>Big all-inclusive resorts</td><td>Many in Cancun and Playa, few in Tulum</td></tr>"
 "<tr><td>Kids and families</td><td>Cancun and Playa are easier, Tulum for a day trip</td></tr>"
 "<tr><td>Typical week, all-inclusive</td><td>$1,400 - $3,200 per person, Tulum often higher</td></tr></table>"
 "<h2>Which one for couples</h2>"
 "<p>Playa del Carmen and Tulum edge ahead. Adults-only resorts around Playa feel secluded and are easier to pair with dinners in town, while Tulum gives you the boutique, barefoot look. Cancun also has excellent adults-only resorts if you want the best price.</p>"
 "<h2>Which one for families</h2>"
 "<p>Cancun and Playa del Carmen. Look at resorts with a water park, a kids club and a short transfer. Tulum works for a day with the ruins and a cenote swim, not as the base for very young kids.</p>"
 "<h2>Which one for groups and bachelorette weekends</h2>"
 "<p>Cancun, because of the nightlife, the shorter transfer and the number of group-friendly resorts. Playa del Carmen is a good second choice if you want to walk to bars and restaurants.</p>"
 "<h2>Things to do near each</h2>"
 "<ul><li><strong>From Cancun:</strong> Isla Mujeres by ferry, snorkeling and the Underwater Museum, Chichen Itza as a long day trip.</li>"
 "<li><strong>From Playa del Carmen:</strong> ferry to Cozumel, cenotes, Xcaret and other eco-parks.</li>"
 "<li><strong>From Tulum:</strong> the ruins, Gran Cenote and Dos Ojos, and the lagoon at Sian Ka'an.</li></ul>"
 "<h2>The bottom line</h2>"
 "<p>If you want value and ease, book Cancun. If you want a town you can walk around, book Playa del Carmen. If you want the look and the history, book Tulum, and plan for a longer transfer and a higher price.</p>"
 "{{TIP|Not sure yet?|Send me your dates and who is traveling and I will price one resort in each area so you can see the real difference.}}",
 [("Is Playa del Carmen or Tulum better?","Playa del Carmen is better for a walkable town, restaurants, bars and family resorts. Tulum is better for ruins, cenotes and a quieter, boutique feel, usually at a higher price."),
  ("Is Cancun or Playa del Carmen cheaper?","They are close, but Cancun has slightly more budget resorts. Playa del Carmen can be a little higher for similar quality."),
  ("How long is the drive from Cancun airport to Tulum?","About 90 minutes, versus about 45 minutes to Playa del Carmen and 20 to 30 minutes to the Cancun Hotel Zone."),
  ("Can I see Tulum from Cancun in a day?","Yes, but it is a long day. Staying in Playa del Carmen or Tulum makes the ruins and cenotes much easier.")],
 [article_node("Cancun vs Playa del Carmen vs Tulum","Which Riviera Maya stop fits your trip, with transfer times and who each suits.","https://wonderlocity.com/guides/cancun-vs-playa-del-carmen-vs-tulum/")],
 _mxrel("cancun-vs-playa-del-carmen-vs-tulum"),"")

# ---------------------------------------------------------------------------
# 3. Best time to visit Cancun and the Riviera Maya
# ---------------------------------------------------------------------------
rich_page("guides/best-time-to-visit-cancun-riviera-maya/index.html","https://wonderlocity.com/guides/best-time-to-visit-cancun-riviera-maya/",
 _MX_CR+[("Best time to visit Cancun",None)],"Best Time to Visit Cancun and the Riviera Maya","mx-isla",
 "Best Time to Visit Cancun and the Riviera Maya: Month by Month | Wonderlocity",
 "The best time to visit Cancun and the Riviera Maya is December to April for weather and May, June and November for value. Seaweed, hurricanes and prices by month.",
 "The best weather in Cancun and the Riviera Maya is from December to April, but that is also the most expensive time, so the best value is May, June and November, while September and October are the cheapest and carry the highest hurricane risk.",
 "{{FACTS|Best weather=December to April;Cheapest months=September and October;Good value=May, June and November;Hurricane season=June to November;Seaweed season=About April to October;Hottest months=July and August}}"
 "<p>There is no bad month to go, only different trade-offs between weather, price and crowds. Here is how the year breaks down.</p>"
 "<h2>December to April: best weather, highest prices</h2>"
 "<p>This is high season. Days are sunny and warm, nights are comfortable and the humidity is low. Expect the highest prices of the year, especially over New Year, spring break and Holy Week (Semana Santa), when rooms are scarce and the best resorts sell out early. Book flights and your resort well ahead for these weeks.</p>"
 "{{FIG|mx-tulum-beach|Palm trees and white sand on the Tulum coast in winter sun}}"
 "<h2>May and June: shoulder season</h2>"
 "<p>Fewer visitors and lower prices on hotels, flights and tours. It gets hotter and more humid each week, but there is still plenty of sun, and beaches are less crowded. It is a good pick for budget travelers who do not mind the heat. Seaweed can start showing up on some beaches.</p>"
 "<h2>July and August: hot, busy with families</h2>"
 "<p>These are the hottest, most humid months, with occasional rain. Many US families travel in school holidays, so prices climb again, though they stay below the winter peak. It is whale shark season off Isla Mujeres, and sea turtle hatchlings head to the water on some beaches.</p>"
 "<h2>September and October: cheapest, with storm risk</h2>"
 "<p>The best deals of the year, especially at all-inclusives, and the fewest crowds. The trade-off is hurricane season: rain increases and the risk of tropical storms is highest. Some restaurants and tour operators close for part of October. If you go, buy travel insurance and pick a resort with a flexible policy.</p>"
 "<h2>November: a sweet spot</h2>"
 "<p>Warm, drier weather, lower prices before the holiday rush, and the Day of the Dead celebrations. The first half of November is one of the best-value weeks of the year.</p>"
 "<h2>The seaweed question</h2>"
 "<p>Sargassum seaweed washes onto Caribbean beaches mostly from about April to October. In 2026 more than 124,000 tons were collected from Quintana Roo beaches between April and August, according to reports in the travel press, with Playa del Carmen, Cancun, Puerto Morelos and Tulum affected most, and Isla Mujeres and Cozumel much less. Resorts rake daily and some use offshore barriers. The amount changes every year and every week, so check a sargassum tracker before you go and ask your resort about the beach you will actually use.</p>"
 "{{TIP|Beat the seaweed|If you travel April to October, ask me about resorts on protected or north-facing beaches, and about Isla Mujeres and Cozumel, which usually see less.}}"
 "<h2>Month at a glance</h2>"
 "<table class='costtable'>"
 "<tr><td>December to April</td><td>Best weather, highest prices</td></tr>"
 "<tr><td>May and June</td><td>Value, getting hot, early seaweed</td></tr>"
 "<tr><td>July and August</td><td>Hottest, family crowds, seaweed</td></tr>"
 "<tr><td>September and October</td><td>Cheapest, storm risk</td></tr>"
 "<tr><td>November</td><td>Warm, drier, good value</td></tr></table>"
 "<h2>My pick</h2>"
 "<p>For weather you will not think about, go in late January to March and book early. For value without much risk, go in the first half of November or in May. For the lowest price and flexible plans, try September or October with insurance.</p>",
 [("What is the cheapest month to go to Cancun?","September and October are usually the cheapest, because it is the peak of hurricane season and the slow period for tourism."),
  ("When is hurricane season in Cancun?","Officially June through November, with the highest risk in September and October."),
  ("When is the seaweed worst in Cancun?","Sargassum typically runs from about April to October and varies by year and by week. Check a current sargassum tracker before you travel."),
  ("Is it too hot in Cancun in summer?","July and August are hot and humid, but resorts have pools and air conditioning, and the sea is warm. Many people still enjoy it, especially at a lower price.")],
 [article_node("Best time to visit Cancun and the Riviera Maya","Month by month weather, prices, hurricane risk and seaweed in Cancun and the Riviera Maya.","https://wonderlocity.com/guides/best-time-to-visit-cancun-riviera-maya/")],
 _mxrel("best-time-to-visit-cancun-riviera-maya"),"")

# ---------------------------------------------------------------------------
# 4. Best beaches in Mexico
# ---------------------------------------------------------------------------
rich_page("guides/best-beaches-in-mexico/index.html","https://wonderlocity.com/guides/best-beaches-in-mexico/",
 _MX_CR+[("Best beaches in Mexico",None)],"Best Beaches in Mexico for Your First Trip","mx-tulum-beach",
 "Best Beaches in Mexico: Cancun, Tulum, Isla Mujeres and Cabo | Wonderlocity",
 "The best beaches in Mexico for a first trip: calm water for kids, scenic stretches for couples and the ones to avoid swimming at, from Cancun to Cabo.",
 "The best beaches in Mexico for most travelers are on the Caribbean coast: Playa Norte on Isla Mujeres and the Cancun Hotel Zone for calm, easy swimming, Tulum for scenery, and Akumal for turtles, while on the Pacific side of Los Cabos you swim only at the calm beaches.",
 "{{FACTS|Calmest water=Playa Norte, Isla Mujeres;Most scenic=Tulum;Easiest with kids=Cancun Hotel Zone resorts;Snorkeling with turtles=Akumal;Caution=Pacific side of Los Cabos}}"
 "<p>Most Mexican resort beaches are public, so your resort matters less than the stretch of coast it sits on. Here are the beaches I would point a first-time visitor to, and the ones where you need to be careful.</p>"
 "<h2>Playa Norte, Isla Mujeres: calm and shallow</h2>"
 "<p>Reached by a short ferry from Cancun, Playa Norte is known for shallow, clear water that stays calm, which makes it a favorite for families and anyone who wants to wade rather than swim. Bring cash for loungers and drinks, and go early before the day-trip boats arrive.</p>"
 "{{FIG|mx-isla|Swimmers and sunbathers in turquoise water on Isla Mujeres}}"
 "<h2>Cancun Hotel Zone: the classic</h2>"
 "<p>The beaches on the Caribbean-facing side are wide with soft white sand, and most resorts have their own stretch. Water conditions vary along the strip, and some areas have stronger waves and flags, so check the color flags and ask the resort which section is calmest. Public beach access is available for anyone.</p>"
 "{{FIG|mx-cancun-aerial|Aerial view of people on a Cancun beach on a sunny day}}"
 "<h2>Tulum: the most scenic</h2>"
 "<p>Palms, white sand and the ruins on the cliff make Tulum the most photographed beach in Mexico. The sea is beautiful but the beaches are narrower and busier, and seaweed can pile up in summer. It is better for a day visit or a couples stay than for toddlers.</p>"
 "{{FIG|mx-tulum-ruins|The Tulum ruins on the cliff above the Caribbean}}"
 "<h2>Playa del Carmen: easy and lively</h2>"
 "<p>Beaches close to town are social, with beach clubs, music and water sports. The sand is fine and the water is easy to enter, but seaweed can be heavy in summer. Walk a few blocks from the main stretch for a quieter spot.</p>"
 "<h2>Akumal: swim with turtles</h2>"
 "<p>A calm bay south of Playa del Carmen where green sea turtles feed on sea grass close to shore. Follow the posted rules: keep your distance, do not touch the turtles and use a licensed guide where required. Wear reef-safe sunscreen.</p>"
 "<h2>Los Cabos: pretty, but know where to swim</h2>"
 "<p>Medano Beach, in the bay, is the calm, social choice for swimming and water sports. Lover's Beach, near the famous arch, is reached by boat or water taxi. On the Pacific side, currents and waves can be dangerous, so do not swim where signs and lifeguards warn against it.</p>"
 "{{FIG|mx-cabo|Boats near the famous rock arch at Cabo San Lucas}}"
 "<h2>Beach safety basics</h2>"
 "<ul><li>Check the flag colors, and do not swim when the flag is red.</li>"
 "<li>Ask your resort about rip currents and sargassum on your stretch.</li>"
 "<li>Use reef-safe sunscreen near coral and in cenotes.</li>"
 "<li>Keep valuables in the room safe, not on the sand.</li></ul>"
 "<h2>Picking a beach by trip type</h2>"
 "<table class='costtable'>"
 "<tr><td>Families with young kids</td><td>Playa Norte or a Cancun resort with calm water</td></tr>"
 "<tr><td>Couples and photos</td><td>Tulum</td></tr>"
 "<tr><td>Snorkeling</td><td>Akumal, Isla Mujeres, Cozumel</td></tr>"
 "<tr><td>Parties and beach clubs</td><td>Playa del Carmen, Cancun</td></tr>"
 "<tr><td>Something different</td><td>Los Cabos and the arch</td></tr></table>"
 "{{TIP|Choose by beach, not just by hotel|Tell me which of these beaches sounds like your trip and I will find resorts on that stretch, with a price for your dates.}}",
 [("What is the best beach in Mexico for families?","Playa Norte on Isla Mujeres and calm sections of the Cancun Hotel Zone are good choices, with shallow, gentle water. Ask your resort about conditions at its stretch."),
  ("Which beach in Mexico has the clearest water?","The Caribbean coast near Tulum and Isla Mujeres is known for turquoise water, though seaweed can cloud some beaches in summer."),
  ("Are Mexican beaches public?","Yes. Beaches in Mexico are federal property and open to everyone, although resorts may reserve loungers and cabanas for guests."),
  ("Is it safe to swim at Los Cabos?","It is safe at calm beaches such as Medano Beach, but the Pacific side has strong currents and waves, so only swim where it is marked safe.")],
 [article_node("Best beaches in Mexico","Beaches in Cancun, Isla Mujeres, Tulum, Akumal and Los Cabos for different kinds of trips.","https://wonderlocity.com/guides/best-beaches-in-mexico/")],
 _mxrel("best-beaches-in-mexico"),"")
