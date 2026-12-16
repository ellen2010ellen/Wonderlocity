# Listicle-style guides (exec'd from build.py after cp_articles.py):
# Cancun packing list, 10 things to know before Cancun, 3 days in Cancun, 15 first-cruise tips.
# Photo keys (mx- and cr-) are registered near the top of build.py in REAL_IMAGES. No em-dashes in output.

_TP_CR = [("Home","/"),("Travel guides","/guides/")]
_TP_ESS = [("Home","/"),("Travel essentials","/essentials/")]
_TP_REL_ALL = [
    ("Cancun all-inclusive packing list","/essentials/cancun-all-inclusive-packing-list/"),
    ("10 things to know before going to Cancun","/guides/things-to-know-before-going-to-cancun/"),
    ("3 days in Cancun","/guides/3-days-in-cancun-itinerary/"),
    ("15 cruise tips for first-timers","/guides/cruise-tips-for-first-timers/"),
    ("Where to go in Mexico the first time","/guides/where-to-go-in-mexico-first-time/"),
    ("Best time to visit Cancun and the Riviera Maya","/guides/best-time-to-visit-cancun-riviera-maya/"),
    ("Cancun vs Riviera Maya cost","/guides/cancun-travel-cost/"),
    ("Best beaches in Mexico","/guides/best-beaches-in-mexico/"),
    ("How much a cruise really costs","/guides/how-much-does-a-cruise-really-cost/"),
    ("Cruise packing list","/essentials/cruise-packing-list/"),
    ("Documents you need for a cruise","/guides/documents-you-need-for-a-cruise/"),
]
def _tprel(path, n=6):
    return [x for x in _TP_REL_ALL if x[1] != path][:n]

# ---------------------------------------------------------------------------
# 1. Cancun all-inclusive packing list
# ---------------------------------------------------------------------------
rich_page("essentials/cancun-all-inclusive-packing-list/index.html","https://wonderlocity.com/essentials/cancun-all-inclusive-packing-list/",
 _TP_ESS+[("Cancun packing list",None)],"What to Pack for a Cancun All-Inclusive Resort","mx-cancun-aerial",
 "What to Pack for Cancun All-Inclusive: The Real List | Wonderlocity",
 "A practical packing list for a Cancun or Riviera Maya all-inclusive week: documents, clothes, reef-safe sunscreen, what resorts provide and what to leave at home.",
 "For a week at a Cancun all-inclusive, pack your passport, two or three swimsuits, light clothes, a pair of water shoes, reef-safe sunscreen and a small waterproof phone pouch. Leave beach towels, big hair dryers and fancy shoes at home, because the resort covers the towels and most dinners are casual.",
 "{{FACTS|Plug type=Same as the US (120V, Type A and B);Tap water=Do not drink it, use bottled or resort water;Sunscreen=Reef-safe for cenotes and eco parks;Bring=Passport, swimsuits, water shoes, small bills;Skip=Beach towels, heavy luggage, jewelry}}"
 "<p>Cancun is an easy packing trip, because you spend most of the day in a swimsuit and the resort supplies a lot. The list below covers what first-timers use every day, plus the few things people forget and then pay resort prices for.</p>"
 "<h2>Documents and money</h2>"
 "<ul><li><strong>Valid US passport.</strong> Check the expiration date well before you fly.</li>"
 "<li><strong>Printed or saved booking confirmation and transfer details.</strong> Phones die and airports have weak signal.</li>"
 "<li><strong>A credit card with no foreign transaction fee</strong> and a debit card as a backup.</li>"
 "<li><strong>Small bills.</strong> US dollars in ones and fives are handy for tips, even though prices outside the resort may be in pesos.</li>"
 "<li><strong>Travel insurance details</strong> and the number to call.</li></ul>"
 "{{FIG|mx-cancun-kite|Aerial view of Cancun hotels along the beach and the turquoise Caribbean}}"
 "<h2>Beach and pool</h2>"
 "<ul><li><strong>Two or three swimsuits</strong>, so one is always dry.</li>"
 "<li><strong>Water shoes.</strong> Useful for rocky entries, cenotes and snorkeling.</li>"
 "<li><strong>Reef-safe sunscreen.</strong> Eco parks and cenotes commonly ask for biodegradable sunscreen and may turn away regular spray, so bring the right kind from home.</li>"
 "<li><strong>A hat and sunglasses.</strong> The sun is strong, even on cloudy days.</li>"
 "<li><strong>A waterproof phone pouch</strong> for pool and boat days.</li>"
 "<li><strong>A cover-up</strong> for walking from the beach to a restaurant.</li></ul>"
 "<h2>Clothes for day and evening</h2>"
 "<p>Daytime is shorts, tank tops and sandals. For evenings, many resorts have a few a-la-carte restaurants that ask for long pants or a nice dress and closed shoes for men, so check the resort's dress code and pack one smart-casual outfit per person. You do not need formal wear.</p>"
 "<ul><li>Light, quick-drying clothes</li><li>A light sweater, since restaurants and rooms are heavily air-conditioned</li>"
 "<li>Comfortable walking sandals and one pair of closed shoes</li>"
 "<li>A light rain jacket if you travel from June to October</li></ul>"
 "<h2>Health and small extras</h2>"
 "<ul><li><strong>Insect repellent</strong>, especially for evenings and jungle excursions.</li>"
 "<li><strong>Basic medicines:</strong> pain relievers, stomach remedies, antihistamines and any prescriptions in the original bottles.</li>"
 "<li><strong>A refillable water bottle.</strong> Tap water is not for drinking in Mexico, but resorts supply purified water.</li>"
 "<li><strong>A portable charger</strong> for excursion days.</li>"
 "<li><strong>A small day bag</strong> that closes.</li></ul>"
 "<h2>What the resort already provides</h2>"
 "<p>Most all-inclusives include beach and pool towels, a hair dryer in the room, soap and shampoo, a safe and a coffee maker. Check your resort's page, but you can usually leave the towels and beach bag at home. Power outlets match the US, so you do not need an adapter.</p>"
 "{{FIG|mx-tulum-beach|Palm trees and a white sand beach near Tulum}}"
 "<h2>What to leave at home</h2>"
 "<ul><li>Valuable jewelry and expensive watches</li><li>Heavy beach towels</li><li>Many pairs of dress shoes</li><li>Large amounts of cash</li></ul>"
 "<h2>Quick checklist</h2>"
 "<table class='costtable'>"
 "<tr><td>Documents</td><td>Passport, confirmation, insurance, cards</td></tr>"
 "<tr><td>Beach</td><td>Swimsuits, water shoes, reef-safe sunscreen, hat</td></tr>"
 "<tr><td>Evening</td><td>One smart-casual outfit, light sweater, closed shoes</td></tr>"
 "<tr><td>Health</td><td>Repellent, medicines, refillable bottle</td></tr>"
 "<tr><td>Skip</td><td>Towels, jewelry, heavy luggage</td></tr></table>"
 "{{TIP|Packing tip|Weigh your bag before you leave for the airport and keep a small empty tote inside, so souvenirs and wet swimsuits have somewhere to go on the way home.}}",
 [("Do I need an adapter in Cancun?","No. Mexico uses the same plug type and voltage as the US, so American chargers and appliances work as they are."),
  ("Can I wear regular sunscreen in the cenotes?","Many cenotes and eco parks ask for biodegradable, reef-safe sunscreen and may not allow regular spray, so bring the right kind from home."),
  ("Do I need to dress up for dinner at an all-inclusive?","Often only at a-la-carte restaurants. Check your resort's dress code and pack one smart-casual outfit per person."),
  ("Can I drink the tap water in Cancun?","Do not drink tap water. Resorts supply purified water, and bottled water is cheap in stores.")],
 [article_node("What to pack for a Cancun all-inclusive resort","A practical packing list for a Cancun or Riviera Maya all-inclusive week.","https://wonderlocity.com/essentials/cancun-all-inclusive-packing-list/")],
 _tprel("/essentials/cancun-all-inclusive-packing-list/"),"")

# ---------------------------------------------------------------------------
# 2. 10 things to know before going to Cancun
# ---------------------------------------------------------------------------
rich_page("guides/things-to-know-before-going-to-cancun/index.html","https://wonderlocity.com/guides/things-to-know-before-going-to-cancun/",
 _TP_CR+[("Before you go to Cancun",None)],"10 Things to Know Before Going to Cancun","mx-isla",
 "10 Things to Know Before Going to Cancun | Wonderlocity",
 "Ten practical tips for a first Cancun trip: passport, water, transfers, money, tipping, sunscreen, seaweed season, plugs, safety and excursions.",
 "Before your first Cancun trip, remember that you need a valid passport, should not drink tap water, should book your airport transfer ahead, and should carry small bills for tips. Check the seaweed and hurricane seasons, bring reef-safe sunscreen and read the current US travel advisory on travel.state.gov.",
 "{{FACTS|Passport=Required for US citizens;Tap water=Do not drink it;Airport transfer=20 to 30 minutes to the Hotel Zone;Best months=December to April;Hurricane season=June to November;Plug type=Same as the US}}"
 "<p>Cancun is one of the easiest international trips from the US, but a few small things catch first-timers out. These are the ten I mention to every client.</p>"
 "<h2>1. You need a valid passport</h2>"
 "<p>US citizens flying to Mexico need a passport. Check the expiration date now and renew early if it is close, since processing times change.</p>"
 "<h2>2. Do not drink the tap water</h2>"
 "<p>Use bottled water or the purified water your resort supplies. That includes brushing your teeth if you are cautious, and asking for drinks without ice outside the resort, where you cannot check the source.</p>"
 "<h2>3. Book your airport transfer ahead</h2>"
 "<p>The airport is close to the Hotel Zone, about 20 to 30 minutes, but the arrivals area can be hectic, with people offering rides. Pre-book a transfer through your resort or an agency so a driver is waiting with your name on a sign.</p>"
 "{{FIG|mx-cancun-aerial|Aerial view of the long Cancun Hotel Zone between the Caribbean Sea and the lagoon}}"
 "<h2>4. Carry small bills</h2>"
 "<p>Many places take US dollars, but exchange rates for dollars are often poor. Pay by card where you can, carry a little cash in pesos for small purchases, and keep dollars in ones and fives for tips.</p>"
 "<h2>5. Tip, even at an all-inclusive</h2>"
 "<p>Tips are not included. A dollar or two for a bartender, more for good table service and a few dollars a day for housekeeping is customary. Your resort may give guidance at check-in.</p>"
 "<h2>6. Bring reef-safe sunscreen</h2>"
 "<p>Cenotes and eco parks commonly require biodegradable sunscreen, and regular spray can be refused at the entrance. It is cheaper to bring it from home.</p>"
 "<h2>7. Know the seaweed and hurricane seasons</h2>"
 "<p>Sargassum seaweed usually arrives from about April to October and changes week to week, so check recent reports for your resort's beach. Hurricane season runs June to November, with the highest risk in September and October. The best weather is December to April, which is also the most expensive time, and our <a href='/guides/best-time-to-visit-cancun-riviera-maya/'>best time to visit guide</a> explains the tradeoffs month by month.</p>"
 "<h2>8. Your plugs will work</h2>"
 "<p>Mexico uses the same outlets and voltage as the US, so you do not need an adapter.</p>"
 "<h2>9. Read the current travel advisory</h2>"
 "<p>The US State Department issues advisories by state, and Quintana Roo, where Cancun sits, has been listed at Level 2, exercise increased caution, in recent updates. Levels change, so check travel.state.gov before you book. In the resort areas, use common sense: take licensed taxis or pre-booked transfers, do not leave drinks unattended and use the room safe.</p>"
 "<h2>10. Plan your excursions before you go</h2>"
 "<p>Day trips to Isla Mujeres, Chichen Itza, Tulum and the cenotes sell out in busy weeks. Decide which two or three you want, compare the resort desk with trusted tour companies, and read recent reviews. For a ready-made plan, see our <a href='/guides/3-days-in-cancun-itinerary/'>3 days in Cancun itinerary</a>.</p>"
 "{{FIG|mx-cenote|A swimmer in a clear blue cenote surrounded by jungle}}"
 "<h2>The short version</h2>"
 "<table class='costtable'>"
 "<tr><td>Documents</td><td>Passport, booking and insurance details</td></tr>"
 "<tr><td>Water</td><td>Bottled or resort purified, never tap</td></tr>"
 "<tr><td>Money</td><td>Card, some pesos, small dollar bills for tips</td></tr>"
 "<tr><td>Timing</td><td>Dec to Apr best weather, Sep and Oct riskiest</td></tr>"
 "<tr><td>Safety</td><td>Check travel.state.gov, use pre-booked transfers</td></tr></table>"
 "{{TIP|What to pack|Our <a href='/essentials/cancun-all-inclusive-packing-list/'>Cancun packing list</a> covers what the resort provides and what to bring.}}" + VIATOR_CANCUN_PLAN,
 [("Is Cancun safe for tourists?","The resort areas of Quintana Roo have been listed at Level 2, exercise increased caution, by the US State Department in recent updates. Check travel.state.gov before booking and use common sense."),
  ("Should I exchange money before going to Cancun?","Not necessarily. Cards work in most places. Carry a little cash in pesos and small US bills for tips."),
  ("How far is the Cancun airport from the Hotel Zone?","Usually 20 to 30 minutes, depending on traffic and which resort you stay at."),
  ("Do I need to tip at an all-inclusive?","Tips are not included. A dollar or two for drinks and a few dollars a day for housekeeping is customary.")],
 [article_node("10 things to know before going to Cancun","Passport, water, transfers, money, tips, sunscreen, seasons and safety for a first Cancun trip.","https://wonderlocity.com/guides/things-to-know-before-going-to-cancun/")],
 _tprel("/guides/things-to-know-before-going-to-cancun/"),"")

# ---------------------------------------------------------------------------
# 3. 3 days in Cancun itinerary
# ---------------------------------------------------------------------------
rich_page("guides/3-days-in-cancun-itinerary/index.html","https://wonderlocity.com/guides/3-days-in-cancun-itinerary/",
 _TP_CR+[("3 days in Cancun",None)],"3 Days in Cancun: What to Do","mx-cancun-aerial",
 "3 Days in Cancun: A Simple Itinerary | Wonderlocity",
 "A relaxed 3-day Cancun plan: a beach day, Isla Mujeres by ferry and a Chichen Itza and cenote day trip, with tips on timing and booking.",
 "In three days in Cancun, spend day one on the beach and Hotel Zone, day two on Isla Mujeres by ferry, and day three on a Chichen Itza and cenote day trip. It balances rest and sightseeing, and it works for couples, friends and families with older kids.",
 "{{FACTS|Day 1=Beach and Hotel Zone;Day 2=Isla Mujeres by ferry;Day 3=Chichen Itza and a cenote;Drive to Chichen Itza=About 2 to 2.5 hours each way;Best for=Couples, friends, families with older kids;Book ahead=The day trip}}"
 "<p>Three days is enough to see the best of Cancun without rushing. This plan puts the easy beach day first, while you shake off the travel, then adds one island day and one big excursion. Swap the order if your flights make a different day easier.</p>"
 "<h2>Day 1: Beach and the Hotel Zone</h2>"
 "<p>Keep the first day simple. Settle in, swim and eat at the resort. If you have energy, walk or take a short ride to the Hotel Zone's public beaches and the viewpoint near Punta Cancun in the late afternoon. Book dinner at one of the resort's a-la-carte restaurants early, since popular ones fill up.</p>"
 "{{FIG|mx-cancun-kite|Aerial view of the Cancun beach with resorts and turquoise water}}"
 "<h2>Day 2: Isla Mujeres</h2>"
 "<p>Take a ferry from Cancun to Isla Mujeres, which is a short ride across the bay. Rent a golf cart to see the island, swim at calm, shallow Playa Norte, and have lunch in town. Many resorts and tour companies also sell boat tours with snorkeling that include the island. Start early to avoid the midday crowd, and return by late afternoon.</p>"
 "{{FIG|mx-isla|Aerial view of Isla Mujeres surrounded by turquoise water}}"
 "<h2>Day 3: Chichen Itza and a cenote</h2>"
 "<p>Chichen Itza is the famous Maya ruin in the Yucatan jungle, roughly two to two and a half hours from Cancun each way, so this is a full day. Most tours combine the ruins with a swim in a cenote and lunch. Bring reef-safe sunscreen, a hat, water and cash for small purchases. Book a reputable tour ahead, because places go fast in the high season.</p>"
 "{{FIG|mx-chichen|The stepped pyramid at Chichen Itza under a blue sky}}"
 "<h2>If you want to swap something</h2>"
 "<ul><li><strong>Prefer a different day trip:</strong> replace Chichen Itza with Tulum and a cenote, which is a shorter drive from Playa del Carmen but a long day from Cancun.</li>"
 "<li><strong>Traveling with young kids:</strong> skip the long Chichen Itza drive and do a snorkeling or beach day closer to the resort.</li>"
 "<li><strong>Want a rest day:</strong> add a spa morning at the resort between days two and three.</li></ul>"
 "<h2>Tips for planning the three days</h2>"
 "<ul><li>Book the Chichen Itza tour before you arrive, since busy weeks sell out.</li>"
 "<li>Check the weather and the seaweed report for the morning of your beach day.</li>"
 "<li>Go to Isla Mujeres early on a weekday if you can.</li>"
 "<li>Keep one flexible afternoon for the pool.</li></ul>"
 "<h2>At a glance</h2>"
 "<table class='costtable'>"
 "<tr><td>Day 1</td><td>Beach, Hotel Zone, sunset at Punta Cancun</td></tr>"
 "<tr><td>Day 2</td><td>Ferry to Isla Mujeres, golf cart, Playa Norte</td></tr>"
 "<tr><td>Day 3</td><td>Chichen Itza, cenote swim, lunch</td></tr></table>"
 "<p>For packing, see our <a href='/essentials/cancun-all-inclusive-packing-list/'>Cancun packing list</a>, and for the practical basics read <a href='/guides/things-to-know-before-going-to-cancun/'>10 things to know before going to Cancun</a>.</p>"
 "{{TIP|Need a custom plan?|Tell me your dates and who is traveling, and I will suggest a three-day plan that fits your pace and budget.}}" + VIATOR_CANCUN_DAYTRIPS,
 [("Is 3 days enough for Cancun?","Yes, for a first taste. Three days covers a beach day, Isla Mujeres and one big excursion like Chichen Itza. A week lets you add Tulum, Playa del Carmen and more rest."),
  ("How far is Chichen Itza from Cancun?","About two to two and a half hours each way by road, so plan on a full day. Most tours combine the ruins with a cenote and lunch."),
  ("How do I get to Isla Mujeres from Cancun?","By ferry. It is a short ride across the bay, and you can rent a golf cart on the island."),
  ("What is the best day trip from Cancun?","Chichen Itza with a cenote is the classic, Isla Mujeres is the easiest, and Tulum is the most scenic.")],
 [article_node("3 days in Cancun: what to do","A relaxed 3-day Cancun itinerary with a beach day, Isla Mujeres and Chichen Itza.","https://wonderlocity.com/guides/3-days-in-cancun-itinerary/")],
 _tprel("/guides/3-days-in-cancun-itinerary/"),"")

# ---------------------------------------------------------------------------
# 4. 15 cruise tips for first-timers (uses her own cruise-line photos)
# ---------------------------------------------------------------------------
rich_page("guides/cruise-tips-for-first-timers/index.html","https://wonderlocity.com/guides/cruise-tips-for-first-timers/",
 _TP_CR+[("15 cruise tips",None)],"15 Cruise Tips for First-Timers","cr-ut-aerial",
 "15 Cruise Tips for First-Timers: What I Tell Every Client | Wonderlocity",
 "Fifteen practical cruise tips for first-timers: booking, cabins, documents, drinks, excursions, seasickness, packing and boarding day.",
 "The best cruise tips for first-timers are to book early, choose the cabin type and location carefully, bring a passport, decide on drinks before you sail, plan your ports, pack in your carry-on what you need on boarding day and arrive early. These fifteen tips cover most of what first-time cruisers get wrong.",
 "{{FACTS|Documents=A passport is the safest choice;Gratuities=Usually charged per person per day;Drinks=Decide before you sail;Seasickness=Book a midship, low cabin;Boarding day=Arrive early, keep documents in your hand luggage}}"
 "<p>A first cruise is easy once you know a few things the brochures skip. These fifteen tips come from the questions first-timers ask me most.</p>"
 "<h2>Before you book</h2>"
 "<p><strong>1. Book early, then watch the price.</strong> Cabins in popular weeks sell out, and many lines let you rebook if the fare drops before final payment.</p>"
 "<p><strong>2. Know the real cost.</strong> The fare is only the start. Gratuities, drinks, excursions and insurance add up, and our guide on <a href='/guides/how-much-does-a-cruise-really-cost/'>what a cruise really costs</a> has a sample budget.</p>"
 "<p><strong>3. Pick the cabin on purpose.</strong> A balcony pays off on scenic cruises like Alaska, and matters less on a short Bahamas trip. See <a href='/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/'>inside vs ocean view vs balcony</a>.</p>"
 "{{FIG|cr-st-pearl|A large cruise ship with pools and slides on the top deck at sea}}"
 "<p><strong>4. Choose the ship, not only the line.</strong> Newer ships have bigger attractions, and older ones are often cheaper and quieter.</p>"
 "<p><strong>5. Sort out your documents.</strong> A passport is the safest choice, and some round-trip US cruises accept a birth certificate and photo ID. Read <a href='/guides/documents-you-need-for-a-cruise/'>the documents guide</a>.</p>"
 "<h2>Money and drinks</h2>"
 "<p><strong>6. Decide on drinks before you sail.</strong> Pre-cruise prices are usually lower than onboard, and every adult in the cabin typically has to buy a package. Read <a href='/guides/are-cruise-drink-packages-worth-it/'>whether a drink package is worth it</a>.</p>"
 "<p><strong>7. Expect gratuities.</strong> Most lines add a daily gratuity per person, and some include it in the fare. Check how yours works.</p>"
 "{{FIG|cr-parrot|Guests enjoying a tropical bar on a cruise ship}}"
 "<p><strong>8. Be careful with excursions.</strong> Ship excursions cost more but the ship waits for you. Independent tours can be cheaper, so leave plenty of time to get back.</p>"
 "<h2>Cabin and comfort</h2>"
 "<p><strong>9. For seasickness, book low and midship.</strong> That is where the ship moves least. Bring motion-sickness remedies if you worry, and ask your doctor first.</p>"
 "<p><strong>10. Pack a power strip without surge protection.</strong> Cabins have few outlets, and many lines ban surge protectors, so check the rules.</p>"
 "{{FIG|cr-msc-oceanview|An ocean view cabin with a large window and a sofa}}"
 "<p><strong>11. Do not overpack formal clothes.</strong> Most nights are smart casual. Our <a href='/essentials/cruise-packing-list/'>cruise packing list</a> shows what to skip.</p>"
 "<h2>Boarding day and port days</h2>"
 "<p><strong>12. Keep your documents in your hand luggage.</strong> Suitcases are delivered to the cabin hours after you board.</p>"
 "<p><strong>13. Arrive at the port early.</strong> Earlier arrival times usually mean shorter lines, but check your boarding window first.</p>"
 "<p><strong>14. Know your all-aboard time.</strong> The ship leaves at the posted time, even if you are still on shore.</p>"
 "{{FIG|cr-cel-sunset|Sunset over the sea from the deck of a cruise ship}}"
 "<p><strong>15. Download the cruise line's app.</strong> You can book dining, check the schedule and message friends onboard, often without paying for internet.</p>"
 "<h2>Quick checklist</h2>"
 "<table class='costtable'>"
 "<tr><td>Before booking</td><td>Budget, cabin type, ship, documents</td></tr>"
 "<tr><td>Before sailing</td><td>Drink plan, excursions, packing, app</td></tr>"
 "<tr><td>Boarding day</td><td>Documents in hand luggage, early arrival</td></tr>"
 "<tr><td>In port</td><td>Know your all-aboard time</td></tr></table>"
 "{{TIP|Need help choosing?|Tell me your dates, budget and who is coming, and I will compare two or three ships so you are not guessing.}}",
 [("What should first-time cruisers know?","Budget for gratuities and extras, pick the cabin and ship on purpose, bring a passport, decide on drinks before sailing and arrive early on boarding day."),
  ("Do I need a passport for a cruise?","US citizens on a round-trip cruise can sometimes sail with a birth certificate and photo ID, but a passport is the safest choice and is recommended by cruise lines."),
  ("Where should I book a cabin to avoid seasickness?","On a lower deck, near the middle of the ship, where it moves least."),
  ("When should I get to the port?","Arrive within your assigned boarding window, and keep your documents in your hand luggage.")],
 [article_node("15 cruise tips for first-timers","Booking, cabins, documents, drinks, excursions and boarding day tips for a first cruise.","https://wonderlocity.com/guides/cruise-tips-for-first-timers/")],
 _tprel("/guides/cruise-tips-for-first-timers/"),"")
