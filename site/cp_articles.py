# Cruise planning guides (exec'd from build.py after mex_articles.py)
# Photo ids (cr- keys) are registered near the top of build.py in REAL_IMAGES.

_CP_CR = [("Home","/"),("Travel guides","/guides/")]
_CP_REL_ALL = [
    ("How much a cruise really costs","/guides/how-much-does-a-cruise-really-cost/"),
    ("Are cruise drink packages worth it","/guides/are-cruise-drink-packages-worth-it/"),
    ("Inside vs ocean view vs balcony","/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/"),
    ("Documents you need for a cruise","/guides/documents-you-need-for-a-cruise/"),
    ("Caribbean cruise for first-timers","/guides/caribbean-cruise-first-timer/"),
    ("Royal Caribbean vs Carnival","/guides/royal-caribbean-vs-carnival/"),
    ("Cruise packing list","/essentials/cruise-packing-list/"),
    ("Cruises from Miami","/cruises/cruises-from-miami/"),
    ("Port Canaveral vs Miami","/cruises/port-canaveral-vs-miami/"),
]
def _cprel(slug, n=6):
    me = "/guides/"+slug+"/"
    return [x for x in _CP_REL_ALL if x[1] != me][:n]

# ---------------------------------------------------------------------------
# 1. How much does a cruise really cost
# ---------------------------------------------------------------------------
rich_page("guides/how-much-does-a-cruise-really-cost/index.html","https://wonderlocity.com/guides/how-much-does-a-cruise-really-cost/",
 _CP_CR+[("What a cruise really costs",None)],"How Much Does a Cruise Really Cost?","cr-ut-aerial",
 "How Much Does a Cruise Really Cost? Fare, Tips, Drinks, Extras | Wonderlocity",
 "The advertised cruise fare is only the start. See what a 7-night cruise really costs for two once you add gratuities, drinks, excursions, parking and insurance.",
 "The price you see online is the cruise fare only. For two adults on a 7-night Caribbean cruise, plan to add roughly $1,100 to $2,300 on top of the fare for taxes, gratuities, a few excursions, some drinks, parking and insurance, so a cruise advertised from $978 per person is more realistically a $3,100 to $4,200 week for two before flights.",
 "{{FACTS|Advertised fare=Cruise only, per person;Daily gratuities=About $17 - $22 per person per day;Drink packages=About $56 - $115 per person per day;Shore excursions=About $50 - $150 per person per port;Wi-Fi=Often $15 - $30 per day;Realistic extras for two=$1,100 - $2,300 per week}}"
 "<p>Cruises look cheap because the headline fare covers your cabin, most meals and the entertainment, and nothing else. Everything else is priced separately. That is not a trick, but if you do not plan for it the final bill can be a surprise. Here is the full picture, line by line.</p>"
 "<h2>What the fare includes</h2>"
 "<p>Your cabin, meals in the main dining room and buffet, most shows, the pools and the kids club. What it usually leaves out: gratuities, alcohol and many drinks, specialty restaurants, Wi-Fi, spa treatments, shore excursions and the cost of getting to the port. Check on the booking page whether taxes and port fees are included in the price you are looking at, because lines show it both ways.</p>"
 "{{FIG|cr-st-pearl|Guests walking through the glowing Pearl on Royal Caribbean Star of the Seas}}"
 "<h2>Gratuities: a daily charge on every cruise</h2>"
 "<p>Most lines add a daily service charge per person, including children, usually billed to your account automatically. In 2026 several lines raised it: Carnival moved to $17 per person per day for standard cabins and $19 for suites, MSC to $17 (and $23 for Yacht Club suites) per night, and Princess and Holland America to $18 and $20. Mainstream lines now generally charge about $17 to $22 per person per day. For two adults on 7 nights that is roughly $240 to $310.</p>"
 "<h2>Drinks: the biggest swing</h2>"
 "<p>Soda, alcohol, specialty coffee and bottled water are extra on most lines. A drink package is a flat daily price, and a per-drink budget is the alternative. Packages run about $56 to $115 per person per day on Royal Caribbean and about $70 on Carnival before tax and service charge, and many lines add 18 to 20 percent. Read our <a href=\"/guides/are-cruise-drink-packages-worth-it/\">drink package guide</a> to work out which is cheaper for you.</p>"
 "<h2>Shore excursions</h2>"
 "<p>Ship excursions often cost about $50 to $150 per person per port. You can book independently, walk off the ship to a beach or a town, or use the shuttle to a beach club for much less. A reasonable plan is one paid excursion and one free day in port.</p>"
 "<h2>Getting there and staying overnight</h2>"
 "<ul><li><strong>Flights:</strong> fly in the day before to avoid missing the ship.</li>"
 "<li><strong>Parking:</strong> roughly $15 to $30 a day at many Florida ports if you drive.</li>"
 "<li><strong>Hotel the night before:</strong> worth it, especially for early boarding.</li>"
 "<li><strong>Travel insurance:</strong> typically a few percent of your trip cost, and worth having.</li></ul>"
 "<h2>A sample 7-night Caribbean budget for two</h2>"
 "<table class='costtable'>"
 "<tr><td>Fare, inside cabin, from $978 per person</td><td>$1,956</td></tr>"
 "<tr><td>Taxes and fees if not included</td><td>$200 - $500</td></tr>"
 "<tr><td>Gratuities, 7 nights</td><td>$240 - $310</td></tr>"
 "<tr><td>Shore excursions, 2 paid</td><td>$200 - $450</td></tr>"
 "<tr><td>Drinks, light spend</td><td>$250 - $500</td></tr>"
 "<tr><td>Parking, insurance, extras</td><td>$250 - $500</td></tr>"
 "<tr><td><strong>Realistic total, before flights</strong></td><td><strong>about $3,100 - $4,200</strong></td></tr></table>"
 "<p>This is an illustration with example numbers, not a quote. Actual fares move with the sailing date, the cabin and the day you book.</p>"
 "{{TIP|Ways to spend less|Sail in the shoulder season, book an inside or ocean view cabin and put the savings into a balcony only where scenery matters, skip the drink package if you have fewer than about six drinks a day, and do one free port day.}}"
 "<h2>The cheapest honest way to cruise</h2>"
 "<p>Pick a 4 to 5 night sailing out of a port you can drive to, choose an inside cabin, and skip packages you will not use. A short cruise from Miami or Port Canaveral costs far less than a full week and is a low-risk way to try cruising for the first time.</p>",
 [("Are cruise fares per person?","Yes, fares are quoted per person based on two people sharing a cabin. A third or fourth person usually pays a lower rate."),
  ("Are gratuities included in the cruise fare?","Usually not. Most lines add a daily gratuity per person to your onboard account automatically, though some bundle it into certain fares or packages."),
  ("What is the cheapest month to cruise?","Early September to October, and early to mid May, are often the lowest fares for the Caribbean, although hurricane season applies in the fall."),
  ("Is it cheaper to book directly with the cruise line?","The fare is generally the same. Booking through a travel advisor can add perks such as onboard credit, price tracking and help if plans change.")],
 [article_node("How much does a cruise really cost","Gratuities, drinks, excursions, parking and insurance on top of the cruise fare, with a sample budget for two.","https://wonderlocity.com/guides/how-much-does-a-cruise-really-cost/")],
 _cprel("how-much-does-a-cruise-really-cost"),"")

# ---------------------------------------------------------------------------
# 2. Are cruise drink packages worth it
# ---------------------------------------------------------------------------
rich_page("guides/are-cruise-drink-packages-worth-it/index.html","https://wonderlocity.com/guides/are-cruise-drink-packages-worth-it/",
 _CP_CR+[("Are drink packages worth it",None)],"Are Cruise Drink Packages Worth It?","cr-parrot",
 "Are Cruise Drink Packages Worth It? The Break-Even Math | Wonderlocity",
 "Is the cruise drink package worth the price? See the 2026 prices on Royal Caribbean, Carnival and Celebrity and how many drinks a day you need to break even.",
 "A cruise drink package is worth it only if you will have roughly six alcoholic drinks a day, because packages cost about $56 to $115 per person per day before an 18 to 20 percent service charge, and every adult in the cabin usually has to buy it.",
 "{{FACTS|Royal Caribbean Deluxe=$56 - $115 pp per day, 18% gratuity;Carnival CHEERS=$69.95 before sailing, $74.95 onboard;Celebrity Classic=From $65 pp per day;Typical drink cap=$12 - $20 per drink;Who can buy=Age 21 and older;Break-even=About 6 drinks a day}}"
 "<p>Drink packages are the most debated extra on a cruise. The honest answer is that they are a great deal for some travelers and a waste for most. The deciding factor is simple math, shown below. Prices are from a fall 2026 comparison of the big lines and change often, so always check the current price for your sailing.</p>"
 "<h2>What the packages cost in 2026</h2>"
 "<table class='costtable'>"
 "<tr><td>Royal Caribbean Deluxe Beverage Package</td><td>$56 - $115 pp per day</td></tr>"
 "<tr><td>Carnival CHEERS!</td><td>$69.95 before sailing, $74.95 onboard</td></tr>"
 "<tr><td>Celebrity Classic</td><td>From $65 pp per day</td></tr></table>"
 "<p>Royal Caribbean uses dynamic pricing, so the same package can cost much less when you buy early. It covers drinks priced up to $14 each and adds an 18 percent gratuity. Carnival covers drinks up to $20 and adds a 20 percent service charge. Celebrity covers up to $12 per drink and also adds 20 percent.</p>"
 "{{FIG|cr-msc-cocktail|A cocktail bar on MSC Seashore}}"
 "<h2>The break-even math</h2>"
 "<p>Take a package at $70 per day. With an 18 to 20 percent charge it is about $83 to $84 a day. A cruise cocktail is often $12 to $14, and with the same percentage added it costs about $14 to $17. Divide: $84 by roughly $14 gives about <strong>six drinks a day</strong>. If you have fewer than that most days, paying per drink is cheaper. Remember that you will not drink six drinks on port days when you are off the ship all afternoon, so be realistic.</p>"
 "<h2>The rules that surprise people</h2>"
 "<ul><li><strong>Everyone in the cabin must buy it.</strong> If one adult wants the package, every adult sharing the cabin generally has to buy it too, with few exceptions.</li>"
 "<li><strong>You must be 21 or older</strong> to buy an alcohol package, and drinks are served one at a time.</li>"
 "<li><strong>It covers the whole cruise,</strong> not just the days you want it.</li>"
 "<li><strong>A price cap applies.</strong> Premium drinks above the limit are not included, or you pay the difference.</li>"
 "<li><strong>Specialty coffees, sodas and bottled water</strong> are often included in the larger packages, which matters if you drink a lot of those.</li></ul>"
 "<h2>Who it is worth it for</h2>"
 "<ul><li>Two adults who both enjoy drinking, on a sea-heavy itinerary with long days on board.</li>"
 "<li>Travelers who order cocktails with lunch and dinner and a few at night.</li>"
 "<li>Those who like coffee, juices and sodas as well as alcohol.</li></ul>"
 "<h2>Who should skip it</h2>"
 "<ul><li>Light drinkers, and anyone drinking one or two a day.</li>"
 "<li>Itineraries with many port days where you will be ashore most of the day.</li>"
 "<li>Families with kids, where a soda package for the kids may be the only drink purchase you need.</li></ul>"
 "{{TIP|Smarter than a package|If you only want a few drinks, load a drink card or set a daily budget. If you do want the package, book it before sailing because the onboard price is usually higher.}}"
 "<h2>My rule of thumb</h2>"
 "<p>Count the drinks you would have on a typical vacation day, multiply by $15, and compare with the package price per day. If the package is not clearly lower, skip it.</p>",
 [("How many drinks do I need to have to make a drink package worth it?","About six alcoholic drinks per day for most packages, once the 18 to 20 percent service charge is included."),
  ("Do all adults in a cabin have to buy the drink package?","Generally yes. Most lines require every adult in the cabin to buy the same package, with rare exceptions."),
  ("Is it cheaper to buy the drink package before the cruise?","Often yes. Carnival, for example, charges $69.95 before sailing and $74.95 onboard, and Royal Caribbean's prices rise closer to departure."),
  ("Does the drink package include a gratuity?","Most add 18 to 20 percent, so budget for the higher total, not only the headline daily price.")],
 [article_node("Are cruise drink packages worth it","The break-even math, 2026 prices and who should skip a cruise drink package.","https://wonderlocity.com/guides/are-cruise-drink-packages-worth-it/")],
 _cprel("are-cruise-drink-packages-worth-it"),"")

# ---------------------------------------------------------------------------
# 3. Inside vs ocean view vs balcony
# ---------------------------------------------------------------------------
rich_page("guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/index.html","https://wonderlocity.com/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/",
 _CP_CR+[("Inside vs balcony cabin",None)],"Inside vs Ocean View vs Balcony: Which Cruise Cabin to Book","cr-msc-oceanview",
 "Inside vs Ocean View vs Balcony Cruise Cabin: What to Book | Wonderlocity",
 "Inside, ocean view or balcony? Compare price, size and when each cruise cabin is worth it, with a real price example for a 7-night Alaska sailing.",
 "Book an inside cabin if you will be out all day and want the lowest price, a balcony if the scenery is the point (Alaska is the best example), and an ocean view only when it is cheaper than a balcony by enough to matter, since on one 7-night Alaska sailing the per-person quote was about $1,071 inside and $1,922 for a balcony.",
 "{{FACTS|Inside=Cheapest, no window;Ocean view=Window, no outdoor space;Balcony=Private outdoor space;Suite=More room and perks;Alaska example, per person=Inside $1,071, balcony $1,922;Gap to plan for=About $850 for a balcony}}"
 "<p>The cabin you choose changes the price more than almost any other decision. Here is how to decide, so you only pay for the space you will actually use.</p>"
 "<h2>Real price example</h2>"
 "<p>One booking site quoted these per-person prices in late 2026 for the Celebrity Edge 7-night Alaska sailing from Seattle on June 25, 2027: <strong>inside $1,071, ocean view $1,668, balcony $1,922, suite $3,599.</strong> The balcony costs about $850 more per person than the inside, which is $1,700 more for two. Prices change daily and by sailing, but the pattern is typical.</p>"
 "{{FIG|cr-msc-balcony|A balcony cabin on MSC Seashore with the sea right outside the door}}"
 "<h2>Inside cabin: the best value</h2>"
 "<p>No window, but the cheapest fare and the same ship, food and shows. Rooms are roughly 150 to 200 square feet, depending on the ship. It suits travelers who are out all day and treat the cabin as a place to sleep. The upside: a very dark room helps with sleep and naps. The downside: no natural light, so you may lose track of time. Some ships now offer inside cabins with a virtual balcony screen showing a live view.</p>"
 "<h2>Ocean view: a window and daylight</h2>"
 "<p>A window or porthole gives you natural light and a view of the sea. Some have an obstructed view because a lifeboat sits in front. It is worth it when the price is close to an inside cabin, and not worth it when it is almost the price of a balcony.</p>"
 "<h2>Balcony: the favorite</h2>"
 "<p>A small private outdoor space with chairs, where you can have coffee at sunrise and watch the ship arrive in port. A balcony typically adds a space of roughly 40 to 55 square feet to the cabin. It is worth the extra money on scenic itineraries such as Alaska, the Norwegian fjords and Hawaii, or when you want a quiet place with a baby, a late sleeper or someone who gets seasick, as the fresh air helps. It is less valuable on a short Bahamas cruise where you are on shore most of the day.</p>"
 "{{FIG|cr-cel-alaska|Passengers watching a glacier from the deck of Celebrity Edge in Alaska}}"
 "<h2>Suites: more room and perks</h2>"
 "<p>A suite gives you more space, a bigger balcony and often priority boarding, a dedicated lounge or restaurant and extra services. At more than double the price of a balcony, it is a splurge for special occasions or for families who need extra room.</p>"
 "<h2>Where in the ship matters</h2>"
 "<ul><li><strong>Mid-ship and lower decks</strong> feel the least motion, a plus if you are prone to seasickness.</li>"
 "<li><strong>Avoid cabins directly under the pool deck or nightclub,</strong> where you may hear noise or chairs being moved.</li>"
 "<li><strong>Cabins close to elevators</strong> save walking, but can be noisier.</li>"
 "<li><strong>Families:</strong> look at connecting cabins or a cabin with a sofa bed.</li></ul>"
 "<h2>Which one for which trip</h2>"
 "<table class='costtable'>"
 "<tr><td>Short Bahamas cruise, budget</td><td>Inside</td></tr>"
 "<tr><td>7-night Caribbean, mostly ashore</td><td>Inside or ocean view</td></tr>"
 "<tr><td>Alaska or fjords</td><td>Balcony</td></tr>"
 "<tr><td>Honeymoon or anniversary</td><td>Balcony or suite</td></tr>"
 "<tr><td>Family of four</td><td>Two connecting cabins or a family balcony</td></tr></table>"
 "{{TIP|Not sure which cabin?|Send me your sailing and I will compare the actual prices for inside, ocean view and balcony so you can see what the upgrade costs for your dates.}}",
 [("Is a balcony worth the money?","It is worth it on scenic itineraries such as Alaska and for quiet mornings, and less so on short cruises where you are ashore most of the day."),
  ("Is an inside cabin okay for a first cruise?","Yes. Many first-timers choose an inside cabin to save money, as most of the time is spent outside the room."),
  ("What is the best deck for a cabin on a cruise ship?","Mid-ship on a lower deck gives the smoothest ride. Avoid the deck directly under the pool or a nightclub."),
  ("Does a cheaper cabin mean worse food or service?","No. Dining, shows and activities are the same in every cabin category. Suites add perks such as priority boarding.")],
 [article_node("Inside vs ocean view vs balcony cruise cabin","How to choose a cruise cabin, with a real price example and which one fits which trip.","https://wonderlocity.com/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/")],
 _cprel("inside-vs-ocean-view-vs-balcony-cruise-cabin"),"")

# ---------------------------------------------------------------------------
# 4. Documents you need for a cruise
# ---------------------------------------------------------------------------
rich_page("guides/documents-you-need-for-a-cruise/index.html","https://wonderlocity.com/guides/documents-you-need-for-a-cruise/",
 _CP_CR+[("Documents for a cruise",None)],"Documents You Need for a Cruise (US Citizens)","cr-passport-clip",
 "Documents You Need for a Cruise: Passport, Birth Certificate, Real ID | Wonderlocity",
 "Do you need a passport for a cruise? What US citizens need for a closed-loop cruise, why a passport is still the smart choice, and what a Real ID does and does not do.",
 "US citizens on a round-trip (closed-loop) cruise from a US port can often sail with an original state-certified birth certificate plus a government photo ID, but every cruise line recommends a passport, and you need one for one-way cruises, repositioning cruises and some ports.",
 "{{FACTS|Safest choice=A valid US passport;Closed-loop minimum=Birth certificate plus photo ID;Passport card=Works for closed-loop, with exceptions;Passport validity=Six months after the cruise is safest;Real ID=Does not prove citizenship;Names=Must match your booking}}"
 "<p>This is the question I get most from first-time cruisers. The rules are more flexible than for flying abroad, but the safest answer is also the simplest: bring a passport. Here is exactly what each option does.</p>"
 "<h2>The short version</h2>"
 "<ul><li><strong>Best:</strong> a valid US passport book.</li>"
 "<li><strong>Allowed on closed-loop cruises:</strong> an original or state-certified birth certificate (not a photocopy) plus a government-issued photo ID, such as a driver's license.</li>"
 "<li><strong>Also allowed on closed-loop cruises:</strong> a passport card, but not for stops in Colombia, Panama or Martinique.</li>"
 "<li><strong>Naturalized citizens:</strong> a naturalization certificate plus photo ID, again original only.</li></ul>"
 "{{FIG|cr-passport-kb|A US passport resting on a laptop keyboard while planning a trip}}"
 "<h2>What is a closed-loop cruise</h2>"
 "<p>A cruise that starts and ends at the same US port, for example a 7-night Caribbean cruise out of Miami or Port Canaveral. One-way cruises, repositioning cruises and cruises that include an international flight need a passport.</p>"
 "<h2>Why you should still bring a passport</h2>"
 "<p>If you miss the ship in a foreign port, get sick, or the itinerary changes and you need to fly home from another country, a birth certificate will not get you through the airport. A passport makes a bad day a manageable one. That is why the cruise lines recommend it even when it is not required.</p>"
 "{{FIG|cr-cel-sunset|Sunset from the deck of Celebrity Edge, the kind of evening a missed ship would cost you}}"
 "<h2>Passport validity</h2>"
 "<p>The safest rule is a passport valid for at least six months after your cruise ends. Some closed-loop sailings are more flexible, but it is not guaranteed, so do not rely on it. Check your expiration date as soon as you book, since a routine passport renewal can take several weeks, so apply early or ask about expedited service.</p>"
 "<h2>What a Real ID does and does not do</h2>"
 "<p>A Real ID driver's license is a good photo ID, and since May 7, 2025 you need a Real ID or a passport to fly within the US. But a driver's license, Real ID or not, does not prove citizenship, so on its own it will not get you onto a cruise. For the flight to your departure port you need a Real ID-compliant license or a passport.</p>"
 "<h2>Children and families</h2>"
 "<p>Children on a closed-loop cruise typically need an original birth certificate, and requirements differ by age, so check your line's rules for kids. If a child travels with only one parent or with grandparents, bring a signed permission letter. Many families simply get passports for the kids so they are covered for any change.</p>"
 "<h2>Before you leave</h2>"
 "<ul><li>Names on your booking must match your travel documents exactly.</li>"
 "<li>Carry documents in your hand luggage, never in a checked bag.</li>"
 "<li>Take photos of your documents and keep a copy at home.</li>"
 "<li>Complete the cruise line's online check-in before the deadline.</li>"
 "<li>Check whether any port on your itinerary needs a passport, a visa or a travel authorization.</li></ul>"
 "{{TIP|Want me to check your itinerary?|Send me your sailing and the ports and I will tell you whether a passport is required for it, and what your family needs.}}",
 [("Do I need a passport for a Caribbean cruise?","Not always, on a round-trip cruise from a US port, but every cruise line recommends it, and you need one if you miss the ship or for one-way sailings."),
  ("Can I cruise with a birth certificate and driver's license?","Yes, on most closed-loop cruises, with an original or state-certified birth certificate and a government photo ID. A photocopy is not accepted."),
  ("Is a Real ID enough to board a cruise?","No. A Real ID is a photo ID but does not prove citizenship. It is needed to fly domestically, though."),
  ("How long should my passport be valid for a cruise?","The safest rule is six months beyond the end of your cruise.")],
 [article_node("Documents you need for a cruise","Passport, birth certificate and Real ID rules for US citizens on a closed-loop cruise.","https://wonderlocity.com/guides/documents-you-need-for-a-cruise/")],
 _cprel("documents-you-need-for-a-cruise"),"")
