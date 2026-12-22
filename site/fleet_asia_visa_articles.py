# Dec 21 2026 batch: MSC fleet guide, MSC Asia guide, cruise documents for non-citizens, Celebrity Edge vs Xcel.
# exec'd from build.py after cayman_keywest_articles.py. No em-dashes in output.

REAL_IMAGES.update({
    "fl-msc-hero": "/img/fleet/msc-fleet-hero.jpg",
    "fl-msc-seaside": "/img/fleet/msc-seaside.jpg",
    "fl-msc-seashore": "/img/fleet/msc-seashore.jpg",
    "fl-msc-ocean-cay": "/img/fleet/msc-ocean-cay.jpg",
    "fl-msc-galleria-suite": "/img/fleet/msc-galleria-suite.jpg",
    "fl-asia-hero": "/img/fleet/msc-asia-hero.jpg",
    "fl-asia-galleria": "/img/fleet/msc-asia-galleria.jpg",
    "fl-cel-hero": "/img/fleet/cel-vs-hero.jpg",
    "fl-cel-ships": "/img/fleet/cel-ships.jpg",
    "fl-cel-decks": "/img/fleet/cel-xcel-decks.jpg",
    "fl-cel-food": "/img/fleet/cel-food.jpg",
    "fl-cel-vibe": "/img/fleet/cel-vibe.jpg",
})

def _A(u, t, ext=False):
    return '<a href="'+u+'"'+(' target="_blank" rel="noopener nofollow"' if ext else '')+'>'+t+'</a>'

_TBL_CSS = ('<style>.wlt{width:100%;border-collapse:collapse;font-size:15px;margin:18px 0}'
            '.wlt th,.wlt td{border-bottom:1px solid #e3e3e3;padding:10px 8px;text-align:left;vertical-align:top}'
            '.wlt th{font-size:12.5px;letter-spacing:.05em;text-transform:uppercase;color:#6b6b6b}'
            '.wlt td:first-child{font-weight:600}</style>')

# ---------------------------------------------------------------------------
# 1. MSC fleet guide
# ---------------------------------------------------------------------------
_FLEET_REL = [
    ("MSC World America from Miami","/cruises/msc-world-america-from-miami/"),
    ("MSC Seaside from Miami","/cruises/msc-seaside-from-miami/"),
    ("MSC Seashore from Port Canaveral","/cruises/msc-seashore-from-port-canaveral/"),
    ("MSC Yacht Club guide","/cruises/msc-yacht-club-guide/"),
    ("MSC in Asia from Shanghai","/cruises/msc-bellissima-asia-from-shanghai/"),
    ("Inside vs ocean view vs balcony","/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/"),
]

rich_page("cruises/msc-ships-compared/index.html","https://wonderlocity.com/cruises/msc-ships-compared/",
 [("Home","/"),("Cruises","/cruises/"),("MSC Cruises","/cruises/msc/"),("MSC ships compared",None)],
 "MSC Ships Compared: Which MSC Cruise Ship Is Right for You","fl-msc-hero",
 "MSC Cruises Ships Compared: World America, Seaside, Seashore and More | Wonderlocity",
 "A plain-English guide to the MSC Cruises fleet: ship classes, which ships sail from Miami and Port Canaveral, what is new with World Asia and World Atlantic, and how to choose.",
 "MSC Cruises now has 24 ships, and the right one depends on where you sail from and what you want to do on board. From Miami, MSC World America is the big flagship and MSC Seaside is the short Bahamas option. From Port Canaveral near Orlando, MSC Seashore is the family pick. In Asia, MSC Bellissima sails from Shanghai. Two more World Class ships, World Asia and World Atlantic, are joining the fleet.",
 _TBL_CSS+
 "{{FACTS|Ships in the fleet=24, after MSC World Asia was delivered in November 2026;Biggest=MSC World America, about 215,863 gross tons;Newest=MSC World Asia, debuting in the Mediterranean in December 2026;Coming next=MSC World Atlantic, from Port Canaveral in November 2027;Private island=Ocean Cay MSC Marine Reserve in the Bahamas;Best for=Choosing a ship by itinerary and style}}"
 "<p>MSC is a European company, and most of its ships sail in the Mediterranean and Northern Europe. A smaller group works from the United States, and one sails in East Asia. That makes the fleet confusing: the same brand sells a three-night Bahamas getaway on a 2017 ship and a week on a brand-new, 215,000-ton flagship. This guide sorts the ships by class, tells you which ones you can actually board from Florida, and explains who each one suits. It is a planning overview, not a deck-by-deck review: each ship we cover in detail has its own guide.</p>"
 "<h2>The MSC fleet in one table</h2>"
 "<table class=\"wlt\"><thead><tr><th>Class</th><th>Ships</th><th>What to know</th></tr></thead><tbody>"
 "<tr><td>World Class</td><td>World Europa (2022), World America (2025), World Asia (delivered November 2026), World Atlantic (2027)</td><td>The biggest and newest. World America is about 215,863 gross tons. MSC has ordered more World Class ships, for eight in total.</td></tr>"
 "<tr><td>Meraviglia-Plus</td><td>Grandiosa (2019), Virtuosa (2021), Euribia (2023)</td><td>Large ships built around a covered, LED-ceiling promenade. Euribia debuted in 2023.</td></tr>"
 "<tr><td>Meraviglia</td><td>Meraviglia (2017), Bellissima (2019)</td><td>The first of the modern big MSC ships. Bellissima is about 171,598 gross tons and sails from Shanghai in 2027.</td></tr>"
 "<tr><td>Seaside and Seaside EVO</td><td>Seaside (2017), Seaview (2018), Seashore (2021), Seascape (2022)</td><td>Sun-loving ships with outdoor promenades and glass walkways. Seaside is about 153,516 gross tons and Seashore about 170,412.</td></tr>"
 "<tr><td>Older classes</td><td>Fantasia, Musica and Lirica ships</td><td>Smaller, older ships that mostly sail in Europe and other regions.</td></tr>"
 "</tbody></table>"
 "<p>Ship sizes and dates in this table are from MSC and cruise-industry sources, and we rounded them. Deployments change by season, so confirm the ship for your sailing date.</p>"
 "<h2>Quick picker: which MSC ship for which trip</h2>"
 "<ul><li><strong>First big-ship Caribbean week from Miami:</strong> MSC World America. It sails seven-night Eastern and Western Caribbean cruises on Saturdays and stops at Ocean Cay. Read the "+_A("/cruises/msc-world-america-from-miami/","World America guide")+".</li>"
 "<li><strong>A short Bahamas getaway:</strong> MSC Seaside, with three-, four- and seven-night Miami cruises that call at Nassau and Ocean Cay. See the "+_A("/cruises/msc-seaside-from-miami/","Seaside guide")+".</li>"
 "<li><strong>Families visiting Orlando:</strong> MSC Seashore from Port Canaveral, which has the Pirates Cove Aquapark and Doremiland kids clubs. See the "+_A("/cruises/msc-seashore-from-port-canaveral/","Seashore guide")+".</li>"
 "<li><strong>A quieter, more private cruise:</strong> MSC Yacht Club, the ship-within-a-ship suite area on several ships. See the "+_A("/cruises/msc-yacht-club-guide/","Yacht Club guide")+".</li>"
 "<li><strong>Something different, in Asia:</strong> MSC Bellissima from Shanghai to Japan and South Korea. See our "+_A("/cruises/msc-bellissima-asia-from-shanghai/","MSC Asia guide")+".</li>"
 "<li><strong>The Mediterranean:</strong> most of the fleet sails there. World Europa was built for the European market, and the new World Asia debuts in the Mediterranean in December 2026.</li></ul>"
 "<h2>The three ships you can board from Florida</h2>"
 "<p>MSC changes its deployments from season to season, so always check your sailing. As of December 2026, three ships anchor the Florida program.</p>"
 "<p><strong>MSC World America</strong> entered service in April 2025 as the second World Class ship and is MSC's largest U.S. flagship. It sails from the MSC terminal at PortMiami, and its weekly seven-night cruises alternate between an Eastern and a Western Caribbean route. It is the best fit if you want the newest MSC product, a water park, and a lot to do on board.</p>"
 "<p><strong>MSC Seaside</strong> was MSC's first ship designed for North American sailing. It is smaller and older than World America, which makes it a good, simple pick for short cruises of three or four nights. Its glass walkways over the water are the signature feature.</p>"
 "{{FIG|fl-msc-seaside|Left: MSC Seaside seen from above at sea. Right: the stern pool deck on MSC Seaside}}"
 "<p><strong>MSC Seashore</strong> is the family ship at Port Canaveral. It is the first of the Seaside EVO class, about 1,112 feet long, with a pirate-themed aquapark, an F1 simulator and a Times Square-style atrium. Check MSC for its current Port Canaveral schedule.</p>"
 "{{FIG|fl-msc-seashore|Left: the Pirates Cove Aquapark on MSC Seashore. Right: the Yacht Club pool deck on MSC Seashore}}"
 "<h2>What is new: World Asia, World Atlantic and more ships</h2>"
 "<p>MSC took delivery of <strong>MSC World Asia</strong> in November 2026, with the naming ceremony in Le Havre on November 28. That brought the fleet to 24 ships. World Asia starts in the Mediterranean in December 2026 and is reported to move to the Southern Caribbean for the winter of 2027 to 2028.</p>"
 "<p><strong>MSC World Atlantic</strong> is next, and it matters for U.S. travelers because it is planned to debut from Port Canaveral in November 2027. MSC has also ordered more World Class ships, which will give the class eight vessels, plus further new ships for the early 2030s. Ship names, dates and ports for those later ships can still change.</p>"
 "<h2>Ocean Cay, MSC's private island</h2>"
 "<p>Most of the Florida itineraries stop at Ocean Cay MSC Marine Reserve. It is a private island in the Bahamas, built on a former sand-mining site, that MSC runs as a marine reserve with beaches, restaurants and cabanas. It is a beach day, not a town, so it suits a relaxed stop between Nassau and sea days.</p>"
 "{{FIG|fl-msc-ocean-cay|Left: MSC World America at Ocean Cay. Right: MSC Seashore at the Ocean Cay pier}}"
 "<h2>Design and cabins: what changes between classes</h2>"
 "<p>On the Meraviglia and Meraviglia-Plus ships the centerpiece is the covered promenade with an LED ceiling, with shops, bars and cafes under it. The Seaside ships look outward instead, with open promenades, big sun decks and glass floors over the sea. The World Class ships push the size further, with a long outdoor promenade, many pools and a lot of restaurants.</p>"
 "{{FIG|fl-msc-galleria-suite|Left: the LED-dome Galleria promenade found on MSC's Meraviglia and Meraviglia-Plus ships. Right: a Yacht Club suite on MSC Grandiosa}}"
 "<p>Cabins range from inside rooms to suites. If you cannot decide between inside, ocean view and balcony, read our "+_A("/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/","cabin guide")+". If you want more space and a quieter deck, look at Yacht Club, which has its own lounge, restaurant and pool, and butler service.</p>"
 "{{TIP|Compare what is in the fare|MSC fares often look low because drinks, specialty dining, Wi-Fi and some activities are extra. Compare the full cost of your week, not only the headline fare. Ask me and I will price two ships side by side.}}"
 "<h2>How to choose</h2>"
 "<ul><li><strong>Pick the itinerary first.</strong> Ocean Cay is on most Florida cruises, so the real differences are the ports and the length of the trip.</li>"
 "<li><strong>Then pick the ship for the people.</strong> Kids and teens do well on Seashore and World America. Couples and friends who want a calmer feel may prefer Yacht Club, or another line altogether.</li>"
 "<li><strong>Check the sailing date.</strong> Ships move between homeports, and Florida ships move seasonally.</li>"
 "<li><strong>Not sure MSC is the right line?</strong> Our "+_A("/cruises/celebrity-vs-royal-caribbean-and-carnival/","Celebrity vs Royal Caribbean vs Carnival")+" comparison can help.</li></ul>"
 "<p>Details last checked in December 2026 against MSC and cruise-industry reporting. Schedules, ships and prices change, so confirm everything before you book.</p>",
 [("How many ships does MSC Cruises have?","MSC Cruises had 24 ships after it took delivery of MSC World Asia in November 2026. More World Class ships are on order."),
  ("What is the biggest MSC ship?","MSC World America, at about 215,863 gross tons, is the largest ship in the MSC fleet and its main flagship for U.S. sailings from Miami."),
  ("Which MSC ships sail from Florida?","As of December 2026, MSC World America and MSC Seaside sail from Miami, and MSC Seashore sails from Port Canaveral. Deployments change by season, so check your sailing date."),
  ("When will MSC World Atlantic sail from Port Canaveral?","MSC World Atlantic is planned to debut from Port Canaveral in November 2027. Dates can change, so confirm before you plan around it."),
  ("What is Ocean Cay?","Ocean Cay MSC Marine Reserve is MSC's private island in the Bahamas. It is a private island that MSC runs as a marine reserve with beaches and restaurants. Most Florida MSC cruises stop there.")],
 [article_node("MSC Ships Compared: Which MSC Cruise Ship Is Right for You","A guide to the MSC Cruises fleet by class, with ships that sail from Florida, what is new, and how to choose.","https://wonderlocity.com/cruises/msc-ships-compared/")],
 _FLEET_REL,"cruise")

# ---------------------------------------------------------------------------
# 2. MSC in Asia (Bellissima from Shanghai)
# ---------------------------------------------------------------------------
_ASIA_REL = [
    ("MSC ships compared","/cruises/msc-ships-compared/"),
    ("Cruising without US citizenship: green cards and visas","/guides/cruise-without-us-citizenship-green-card-and-visas/"),
    ("MSC Yacht Club guide","/cruises/msc-yacht-club-guide/"),
    ("Documents you need for a cruise","/guides/documents-you-need-for-a-cruise/"),
    ("MSC World America from Miami","/cruises/msc-world-america-from-miami/"),
]

rich_page("cruises/msc-bellissima-asia-from-shanghai/index.html","https://wonderlocity.com/cruises/msc-bellissima-asia-from-shanghai/",
 [("Home","/"),("Cruises","/cruises/"),("MSC Cruises","/cruises/msc/"),("MSC in Asia",None)],
 "MSC in Asia: Cruising From Shanghai to Japan and South Korea","fl-asia-hero",
 "MSC Bellissima in Asia 2027: Shanghai, Japan and South Korea Cruises | Wonderlocity",
 "MSC Bellissima sails short cruises from Shanghai to Japan and South Korea in 2027. Ports, sample itineraries, fares, and what U.S. travelers need to know about entry rules.",
 "In 2027, MSC Bellissima sails short round-trip cruises from Shanghai to Japan and South Korea, mostly four and five nights, with ports like Jeju, Busan, Fukuoka, Kagoshima and Naha, plus a few nine- and ten-night itineraries. It is a very different trip from a Caribbean cruise: a long flight, an entry rule to check for China, and fares that can be lower than most U.S. cruises.",
 _TBL_CSS+
 "{{FACTS|Ship=MSC Bellissima, Meraviglia class, built in 2019;Homeport=Shanghai, China, with some Tokyo, Busan and Incheon starts;Typical length=4 to 5 nights, with some 9 to 10 night itineraries;Ports=Jeju, Busan, Fukuoka, Sasebo, Kagoshima, Naha and more;Example fares=Inside cabins from about $489 to about $820 on sample 2027 sailings;Best for=Adding a cruise to a trip to East Asia}}"
 "<p>MSC is the biggest international brand sailing in East Asia in 2027, and one of only two international lines operating year-round in the region. For a traveler in the United States, this is not a casual weekend cruise: you fly to China or to your start port, you check entry rules, and you plan the trip like an Asia vacation. In return you can visit two or three countries in four or five nights, and the fares on the ship itself are often low. Here is what the program looks like, what it costs, and what to check before you go.</p>"
 "<h2>The ship: MSC Bellissima</h2>"
 "<p>MSC Bellissima entered service in 2019 as the second ship of the Meraviglia class, and she is a sister of MSC Meraviglia. She is about 171,598 gross tons, and carries about 4,500 guests at double occupancy, up to roughly 5,700 at full capacity. Like other big MSC ships she has a Yacht Club area with a private lounge, restaurant and pool, and a covered promenade with an LED ceiling, a signature of the class.</p>"
 "{{FIG|fl-asia-galleria|The LED-dome Galleria promenade, a signature of MSC's Meraviglia and Meraviglia-Plus ships}}"
 "<p>MSC has scheduled her for cruises from Shanghai starting in January 2027, and she is due back in Shanghai in mid-January. Some sailings may start in other Asian ports, so check the departure port for your date.</p>"
 "<h2>Sample itineraries</h2>"
 "<p>Itineraries are short and repeat through the season, with Shanghai as the usual start and end. These are examples of what MSC and agencies list for 2027. Always confirm the exact ports and times for the date you want.</p>"
 "<table class=\"wlt\"><thead><tr><th>Length</th><th>Route</th></tr></thead><tbody>"
 "<tr><td>4 to 5 nights</td><td>Shanghai, Jeju, Busan, Shanghai</td></tr>"
 "<tr><td>4 to 5 nights</td><td>Shanghai, Jeju, Fukuoka, Shanghai</td></tr>"
 "<tr><td>5 nights</td><td>Shanghai, Jeju, Busan, Fukuoka, Shanghai</td></tr>"
 "<tr><td>5 nights</td><td>Shanghai, Kagoshima, Fukuoka, Shanghai</td></tr>"
 "<tr><td>4 nights</td><td>Shanghai, Naha (Okinawa), Shanghai</td></tr>"
 "<tr><td>5 nights</td><td>Shanghai, Jeju, Busan, Sasebo, Shanghai</td></tr>"
 "<tr><td>9 to 10 nights</td><td>Combinations such as Shanghai, Jeju, Fukuoka, Shanghai, Naha, Kagoshima, Shanghai</td></tr>"
 "<tr><td>5 nights</td><td>A late January 2027 sailing listed with Busan, Fukuoka, Shanghai and Jeju (Gangjeong)</td></tr>"
 "</tbody></table>"
 "<p>The ship usually spends part of the day in each port, so these are sampler cruises. You get a taste of a city, not a long stay.</p>"
 "<h2>Entry rules for U.S. citizens</h2>"
 "<p>This is the part to read carefully. Rules depend on your passport, not on where you live, and they change. The summary below is for holders of a U.S. passport. If you hold another passport, read our guide to "+_A("/guides/cruise-without-us-citizenship-green-card-and-visas/","cruising without U.S. citizenship")+" and ask me to check your case.</p>"
 "<ul><li><strong>China.</strong> U.S. citizens are not on China's general 30-day visa-free list. China does allow foreign tourist groups of two or more people, organized and received by a China-registered travel agency, to enter visa-free from a cruise ship at a list of cruise ports that includes Shanghai, for up to 15 days, as long as the group continues with the ship to its next scheduled port. Cruise passengers on MSC's Shanghai sailings usually use this route, but confirm it with MSC or your advisor before you book. Most foreign visitors also have to complete China's online arrival card, so ask whether it applies to your sailing.</li>"
 "<li><strong>Japan.</strong> U.S. citizens do not need a visa for stays of up to 90 days for tourism. Your passport must be valid for the length of your stay.</li>"
 "<li><strong>South Korea.</strong> U.S. citizens can enter visa-free for tourism, and South Korea has extended its temporary exemption from the K-ETA authorization for U.S. travelers through December 31, 2027.</li></ul>"
 "{{TIP|Do this before you book flights|Ask MSC or me how the China cruise-group entry works for your sailing and your passport. If you need a standard Chinese visa instead, apply well before you travel. Do not buy non-refundable flights until the entry rule is clear.}}"
 "<h2>The ports at a glance</h2>"
 "<p>This is a general overview of the stops, not a port-by-port plan. We will add detailed port guides as we cover them.</p>"
 "<ul><li><strong>Shanghai:</strong> the start and end of most sailings. It is a huge city. If you can, arrive a day or two early to see the Bund and the old streets before boarding.</li>"
 "<li><strong>Jeju, South Korea:</strong> a volcanic island known for coastlines and nature rather than a big city. Ships often call at the Gangjeong or Seogwipo side.</li>"
 "<li><strong>Busan, South Korea:</strong> a large port city with beaches, markets and colorful hillside neighborhoods.</li>"
 "<li><strong>Fukuoka, Japan:</strong> a food city, well known for ramen and street stalls, and close to the cruise terminal.</li>"
 "<li><strong>Kagoshima and Naha, Japan:</strong> Kagoshima has a view of an active volcano, and Naha is the main city of Okinawa, with a different culture and warmer weather.</li></ul>"
 "<h2>What it costs</h2>"
 "<p>Listed fares on these cruises are low compared with most U.S. sailings. Public agency listings for 2027 show inside cabins from about $489 for a four-night cruise in January, about $559 to $629 for a five-night cruise, and up to roughly $820 for some summer five-night sailings. Cabins above inside cost more, and Yacht Club suites cost the most. These are per-person prices based on two sharing, and they change daily.</p>"
 "<p>Remember what the fare does not include. For most American travelers, <strong>the flight to Shanghai and the hotel before the cruise cost more than the cruise itself</strong>. Add drinks, Wi-Fi, excursions and any visa or arrival-card costs.</p>"
 "<h2>Who this cruise is for, and who should skip it</h2>"
 "<ul><li><strong>Good fit:</strong> travelers who already plan a trip to China, Japan or Korea, people who want to see several countries without packing and unpacking, and travelers who want a low-cost, short add-on to an Asia vacation.</li>"
 "<li><strong>Not the best fit:</strong> anyone who wants a beach-and-pool Caribbean week, families who need short flights, and travelers who do not want to deal with entry rules for China.</li></ul>"
 "<p>If you want the Caribbean version of MSC, start with our "+_A("/cruises/msc-ships-compared/","MSC ships compared")+" guide. If you want me to check an Asia sailing, tell me your passport, dates and group, and I will price it and confirm the entry rules.</p>"
 "<p>Details last checked in December 2026 against MSC, agency listings and government sources. Schedules, fares and entry rules change, so confirm everything before you book.</p>",
 [("Does MSC sail from Shanghai?","Yes. In 2027 MSC Bellissima sails round-trip cruises from Shanghai to Japan and South Korea, mostly four and five nights, with some longer itineraries."),
  ("Do U.S. citizens need a visa for an MSC cruise from Shanghai?","U.S. citizens do not have general visa-free entry to China. China allows foreign tourist groups arriving by cruise ship at designated ports, including Shanghai, to enter without a visa for up to 15 days if they continue with the ship. Confirm how this applies to your sailing with MSC or your advisor before you book."),
  ("Do U.S. citizens need a visa for Japan?","No visa is required for tourist stays of up to 90 days with a U.S. passport, according to Japan's embassy."),
  ("Do I need K-ETA for South Korea?","South Korea has extended its K-ETA exemption for U.S. travelers through December 31, 2027, so U.S. citizens do not need it for 2027 trips. Check again before you travel."),
  ("How much does an MSC Asia cruise cost?","Sample 2027 fares for inside cabins ran from about $489 to about $820 per person, depending on length and date. Flights, hotels, drinks and excursions are extra."),
  ("What is the cruise ship like?","MSC Bellissima is a 2019 Meraviglia-class ship of about 171,598 gross tons, with a covered LED-ceiling promenade, pools, theater shows and a Yacht Club area.")],
 [article_node("MSC in Asia: Cruising From Shanghai to Japan and South Korea","MSC Bellissima sails short cruises from Shanghai to Japan and South Korea in 2027. Itineraries, fares, and entry rules for U.S. travelers.","https://wonderlocity.com/cruises/msc-bellissima-asia-from-shanghai/")],
 _ASIA_REL,"cruise")

# ---------------------------------------------------------------------------
# 3. Cruising without US citizenship
# ---------------------------------------------------------------------------
_VISA_REL = [
    ("Documents you need for a cruise (U.S. citizens)","/guides/documents-you-need-for-a-cruise/"),
    ("Bimini, Bahamas cruise port guide","/guides/bimini-bahamas-cruise-port-guide/"),
    ("Celebration Key guide","/guides/celebration-key-carnival-cruise-guide/"),
    ("MSC in Asia from Shanghai","/cruises/msc-bellissima-asia-from-shanghai/"),
    ("Cruise packing list","/essentials/cruise-packing-list/"),
    ("Plan with me","/plan/"),
]

rich_page("guides/cruise-without-us-citizenship-green-card-and-visas/index.html","https://wonderlocity.com/guides/cruise-without-us-citizenship-green-card-and-visas/",
 [("Home","/"),("Travel guides","/guides/"),("Cruising without U.S. citizenship",None)],
 "Cruising Without U.S. Citizenship: Green Card, Visas, the Bahamas and Europe","cr-passport-clip",
 "Cruise Without U.S. Citizenship: Green Card, Visa and Passport Rules (2027) | Wonderlocity",
 "What green card holders, visa holders and non-U.S. citizens need for a cruise from the U.S.: passports, Bahamas rules, Europe and Schengen visas, EES and ETIAS, and how to check.",
 "If you are not a U.S. citizen, the cruise line and U.S. Customs and Border Protection are only part of the picture. Your <strong>passport nationality</strong> and the <strong>countries the ship visits</strong> decide whether you need a visa. A green card lets you return to the U.S., but it does not replace a visa for the Bahamas beyond 30 days or for Europe. Check every port, and carry your passport.",
 _TBL_CSS+
 "{{FACTS|Who this is for=Green card holders, visa and ESTA travelers, and non-U.S. citizens planning cruises;What decides visas=Your passport nationality and each port the ship visits, not only where you live;U.S. side=Original green card is needed to board, and closed-loop rules apply;Bahamas=Green card plus a passport from your country of birth for stays up to 30 days;Europe=Many nationalities need a Schengen visa, and ETIAS has no start date yet}}"
 "<p>Most cruise articles are written for U.S. citizens, who can sail round trip from Miami or Port Canaveral with a birth certificate and a photo ID. If you live in the U.S. on a green card, a work or student visa, or the Visa Waiver Program, or if you plan to visit family abroad, the rules are different, and the mistake is expensive: a missed visa can mean you are refused at the terminal or at the first port. This guide explains the basics in plain English and shows you how to check your own case. It is general information, not legal advice. Rules change, so confirm with the official sources linked below.</p>"
 "<h2>First, the two questions that decide everything</h2>"
 "<ul><li><strong>What passport do you hold?</strong> Visa rules for most countries follow the passport you hold, not the country where you live. A person with a green card and a passport from another country follows the rules for that passport.</li>"
 "<li><strong>Is the cruise closed-loop?</strong> A closed-loop cruise starts and ends at the same U.S. port, such as Miami to Miami, and visits at least one foreign port. If you sail from one U.S. port and end in another, or finish abroad, it is not closed-loop and more documents apply.</li></ul>"
 "<h2>U.S. green card holders (permanent residents)</h2>"
 "<p>U.S. Customs and Border Protection does not require a lawful permanent resident to carry a passport for travel, including by sea. But the countries you visit usually do require one, and some also require a visa. Cruise lines are clear about the green card: you must show the <strong>original</strong> Permanent Resident Card to board, a photocopy is not accepted, and it must be valid for the whole sailing.</p>"
 "<p>Our advice is simple: carry both your green card and your passport from your country of citizenship, even on a closed-loop cruise. If you miss the ship, or a port wants to see your passport, it is the document you will need.</p>"
 "<h2>The Bahamas: the rule that surprises people</h2>"
 "<p>Many Caribbean cruises stop in the Bahamas, including Nassau, Celebration Key and Ocean Cay. The Bahamas government's tourism site says that U.S. residents who are not U.S. citizens need an <strong>original green card and a valid national passport from their country of birth for visits of up to 30 days</strong>. For visits longer than 30 days, they need the passport and a Bahamas visa. The passport must be valid for at least six months when you arrive.</p>"
 "<p>The Bahamas also says that anyone who would normally need a visa for the Bahamas must get one to arrive by cruise ship. Some third-party sites say green card holders need no visa for up to 90 days, which conflicts with the official wording. When sources conflict, trust the official one and ask the Bahamas immigration office or me.</p>"
 "<p>Official page: "+_A("https://www.bahamas.com/entry-requirements","Bahamas entry requirements",True)+".</p>"
 "<h2>Visa holders and ESTA travelers</h2>"
 "<p>If you are in the U.S. on a work, student or visitor visa, or you visit on the Visa Waiver Program, you must have a valid passport, and your U.S. status must allow you to return after the cruise. Closed-loop cruise rules let many nonimmigrants take cruises that stay within neighboring territories and adjacent islands, but you may need to re-apply for admission if the itinerary goes farther or you do not return with the ship. This is an area where small details matter, so check your own status with an immigration attorney or the CBP before you book.</p>"
 "<p>Official CBP site: "+_A("https://www.cbp.gov","cbp.gov",True)+".</p>"
 "<h2>Europe: Schengen visas, EES and ETIAS</h2>"
 "<p>Mediterranean and Northern Europe cruises stop in many countries in the Schengen Area. Whether you need a Schengen visa depends on your <strong>nationality</strong>. A U.S. green card does not replace a Schengen visa if your passport requires one, so apply early through the embassy or consulate of your main destination, and plan time for the appointment. If your nationality is visa-free, the rules for short stays still apply.</p>"
 "<p>Two EU systems are in the news:</p>"
 "<ul><li><strong>EES (Entry/Exit System):</strong> the EU's biometric border check began on October 12, 2025 and was reported fully in operation from April 2026. Expect fingerprints and a photo on your first entry.</li>"
 "<li><strong>ETIAS:</strong> this is a pre-travel authorization for visa-exempt travelers. As of December 2026 it has <strong>not started</strong>, no applications are being accepted and nobody needs it yet. Reports say the EU is aiming for 2027 at the earliest, and it promises several months of notice. Be careful with websites that sell ETIAS applications now: they are not official.</li></ul>"
 "<p>Official EU site: "+_A("https://travel-europe.europa.eu/en","travel-europe.europa.eu",True)+".</p>"
 "<h2>Asia and other long-haul cruises</h2>"
 "<p>These cruises are usually not closed-loop, and rules are set by each country. For example, on an MSC cruise from Shanghai, China's visa-free rule for cruise groups depends on your passport and on how the group is organized. See our "+_A("/cruises/msc-bellissima-asia-from-shanghai/","MSC in Asia guide")+" for the U.S.-passport rules, and ask me to check yours.</p>"
 "<h2>A simple checklist before you book</h2>"
 "<ol><li>Write down your <strong>passport nationality</strong>, your U.S. status (citizen, green card, visa or ESTA) and the full list of ports.</li>"
 "<li>Check each port country's entry rules for your passport on its official website or with the embassy.</li>"
 "<li>Check that your passport is valid for at least six months after the trip, and that it has blank pages.</li>"
 "<li>Check the cruise line's document page for your sailing. It lists what it needs at the terminal.</li>"
 "<li>Take originals, not copies: green card, passport, visas and any I-94 or approval you hold.</li>"
 "<li>Keep digital copies on your phone, and a paper copy in a separate bag.</li></ol>"
 "{{TIP|How I can help|Send me your passport nationality, your U.S. status and the cruise itinerary, and I will check the port-by-port rules and tell you what to confirm. Please never send passport or green card numbers, only the country and the status.}}"
 "<p>Details last checked in December 2026. This is general information from official and industry sources, not legal advice. Entry rules change often, so confirm with the official source before you travel.</p>",
 [("Can a green card holder go on a cruise without a passport?","On a closed-loop cruise, U.S. rules let a green card holder board and return with the original card. But the countries you visit usually require a passport, and some require a visa, so you should carry your passport from your country of citizenship."),
  ("Do green card holders need a visa for the Bahamas?","The Bahamas says U.S. residents who are not citizens need an original green card and a passport from their country of birth for up to 30 days, and a Bahamas visa for longer stays. Nationalities that normally need a Bahamas visa must get one to arrive by cruise ship. Check your nationality on the official site."),
  ("Do I need a Schengen visa for a Mediterranean cruise?","It depends on your nationality, not on your green card. If your passport requires a Schengen visa, you generally need one before you go, so check the embassy of your main destination."),
  ("Is ETIAS required in 2026?","No. As of December 2026 ETIAS has not started, no applications are accepted and nobody needs it to travel. The EU says it will announce the start date several months ahead, and reports point to 2027 at the earliest."),
  ("What is a closed-loop cruise?","A closed-loop cruise begins and ends at the same U.S. port and calls at a foreign port. Different document rules apply to these cruises than to one-way or long-haul sailings.")],
 [article_node("Cruising Without U.S. Citizenship: Green Card, Visas, the Bahamas and Europe","What green card holders, visa holders and non-U.S. citizens need for a cruise from the U.S., including the Bahamas, Europe, EES and ETIAS.","https://wonderlocity.com/guides/cruise-without-us-citizenship-green-card-and-visas/")],
 _VISA_REL,"")

# ---------------------------------------------------------------------------
# 4. Celebrity Edge vs Xcel
# ---------------------------------------------------------------------------
_CEL_REL = [
    ("Celebrity Edge ship guide","/cruises/celebrity-edge-ship-guide/"),
    ("Celebrity Xcel ship guide","/cruises/celebrity-xcel-ship-guide/"),
    ("Celebrity Edge in Alaska, 2027","/cruises/celebrity-edge-alaska-2027-from-seattle/"),
    ("Celebrity Xcel from Miami, 2026-2027","/cruises/celebrity-xcel-caribbean-from-miami-2026-2027/"),
    ("The Bazaar on Celebrity Xcel","/cruises/celebrity-xcel-bazaar-mosaic-spice-cafe/"),
    ("Celebrity vs Royal Caribbean vs Carnival","/cruises/celebrity-vs-royal-caribbean-and-carnival/"),
]

rich_page("cruises/celebrity-edge-vs-xcel/index.html","https://wonderlocity.com/cruises/celebrity-edge-vs-xcel/",
 [("Home","/"),("Cruises","/cruises/"),("Celebrity Cruises","/cruises/celebrity/"),("Edge vs Xcel",None)],
 "Celebrity Edge vs Celebrity Xcel: Which Ship Should You Book?","fl-cel-hero",
 "Celebrity Edge vs Xcel: Size, Dining, Cabins and Itineraries Compared | Wonderlocity",
 "Celebrity Edge or Celebrity Xcel? A side-by-side comparison of size, what is new, cabins, dining, kids, itineraries and fares, with a clear recommendation for each type of traveler.",
 "Celebrity Edge and Celebrity Xcel belong to the same Edge Series, so they look and feel alike. Xcel is newer (November 2025), bigger and has more new spaces, and she sails Caribbean cruises from Miami in winter and Europe in summer 2027. Edge is older (December 2018), a bit smaller, and in summer 2027 she sails seven-night Alaska cruises from Seattle. Pick Xcel for a Caribbean winter from Florida, and Edge if Alaska or Australia is your goal.",
 _TBL_CSS+
 "{{FACTS|Edge=Entered service December 2018, about 130,000 gross tons, about 2,900 guests;Xcel=Entered service November 2025, about 141,000 gross tons, about 3,260 guests;Edge sails=Alaska from Seattle in summer 2027, Australia and New Zealand;Xcel sails=Caribbean from Miami in winter, Europe in summer 2027;Both=Adult-leaning, design-led, with the Magic Carpet and Infinite Veranda cabins;Best for=Couples, friends and adult travelers who like good food and a calmer ship}}"
 "<p>If you like Celebrity's modern, adult-leaning style but cannot decide between its two newest-looking ships, this is the comparison to read. Both ships are covered in detail in our "+_A("/cruises/celebrity-edge-ship-guide/","Edge guide")+" and "+_A("/cruises/celebrity-xcel-ship-guide/","Xcel guide")+". Here we put them side by side.</p>"
 "{{FIG|fl-cel-ships|Left: Celebrity Edge in Alaska. Right: Celebrity Xcel in the Caribbean. Photos: Celebrity Cruises}}"
 "<h2>The numbers side by side</h2>"
 "<table class=\"wlt\"><thead><tr><th></th><th>Celebrity Edge</th><th>Celebrity Xcel</th></tr></thead><tbody>"
 "<tr><td>Entered service</td><td>December 2018</td><td>November 2025</td></tr>"
 "<tr><td>Length</td><td>About 1,004 ft</td><td>About 1,073 ft</td></tr>"
 "<tr><td>Gross tonnage</td><td>About 130,000</td><td>About 141,000</td></tr>"
 "<tr><td>Guests (double occupancy)</td><td>About 2,900</td><td>About 3,260</td></tr>"
 "<tr><td>Staterooms</td><td>1,467</td><td>1,646</td></tr>"
 "<tr><td>Dining signature</td><td>Eden, Fine Cut Steakhouse</td><td>The Bazaar (replaces Eden), Mosaic, Bora, Spice Cafe</td></tr>"
 "<tr><td>2027 sailings</td><td>Alaska from Seattle, then Australia and New Zealand</td><td>Caribbean from Miami in winter, Europe in summer</td></tr>"
 "<tr><td>Example fare in our guides</td><td>Alaska from about $805 per person</td><td>Caribbean from about $978 per person</td></tr>"
 "</tbody></table>"
 "<p>Sizes and guest counts are rounded from Celebrity and cruise-industry sources, and guest counts vary by source. Fares are examples listed by Cruiseweb for seven-night sailings and change daily.</p>"
 "<h2>What is different on Xcel</h2>"
 "<p>Xcel keeps the Edge Series look, including the orange Magic Carpet platform, and adds seven new spaces. The Bazaar is a three-deck venue that replaces Eden. Bora is a Mediterranean rooftop restaurant. The Pool Club was redesigned with a pool valet and cabanas, the spa is Celebrity's largest, and the ship has the first Celebrity Flagship store. For nightlife, she adds The Attic, an adults-only lounge with retro games, a hidden speakeasy called IYKYK and a country dance party at the Saddle Up Saloon.</p>"
 "{{FIG|fl-cel-decks|Left: the rooftop deck on Celebrity Xcel. Right: the Pool Club on Celebrity Xcel. Photos: Celebrity Cruises}}"
 "<h2>What Edge still does better</h2>"
 "<p>Edge is the ship to pick for the itinerary. In summer 2027 she sails seven-night Alaska cruises from Seattle, and she spends the earlier part of 2027 in Australia and New Zealand, so she is the Edge Series choice for those regions. She also has more than 900 Infinite Veranda staterooms, 16 single staterooms for solo travelers, and over 4,000 pieces of art on board. See our "+_A("/cruises/celebrity-edge-alaska-2027-from-seattle/","Alaska guide")+".</p>"
 "{{FIG|fl-cel-food|Left: a steak dish at Fine Cut Steakhouse on Celebrity Edge. Right: the Spice Cafe on Celebrity Xcel. Photos: Celebrity Cruises}}"
 "<h2>Cabins</h2>"
 "<p>Both ships use Infinite Veranda staterooms, a glass-enclosed porch that opens at the top and gives more floor space than a regular balcony. At launch, Xcel listed 198 suites, 163 AquaClass staterooms, 299 Concierge Class staterooms, 664 veranda and Infinite Veranda staterooms, 153 ocean view and 169 inside rooms. Suite and AquaClass guests get extra perks, and AquaClass guests have access to the Blu restaurant. If you are choosing a cabin type, read our "+_A("/guides/inside-vs-ocean-view-vs-balcony-cruise-cabin/","cabin guide")+".</p>"
 "<h2>Kids and families</h2>"
 "<p>Both ships are built mainly for adults. Celebrity has Camp at Sea for children, but there are fewer kids on board and fewer attractions than on Royal Caribbean or Carnival. Families who want water slides and a big kids' zone are usually happier on a mainstream family ship. See "+_A("/cruises/celebrity-vs-royal-caribbean-and-carnival/","Celebrity vs Royal Caribbean vs Carnival")+" for the full comparison.</p>"
 "{{FIG|fl-cel-vibe|Left: the sunset walk on the upper deck of Celebrity Edge. Right: the Celebrity Flagship store on Celebrity Xcel. Photos: Celebrity Cruises}}"
 "<h2>Our pick</h2>"
 "<ul><li><strong>Choose Xcel</strong> for a Caribbean cruise from Miami in winter 2026 to 2027, for a Europe cruise in summer 2027, or if you want the newest venues and the biggest spa.</li>"
 "<li><strong>Choose Edge</strong> for Alaska from Seattle in 2027, or for Australia and New Zealand, or if you prefer a slightly smaller ship.</li>"
 "<li><strong>Choose another line</strong> if you travel with young kids and want a water park, or if you want the lowest fare. Celebrity fares are usually above mainstream lines.</li></ul>"
 "<p>Details last checked in December 2026. Celebrity Cruises changes schedules, venues and prices, so confirm everything before you book.</p>",
 [("What is the difference between Celebrity Edge and Celebrity Xcel?","Both are Edge Series ships. Xcel is newer (November 2025), longer at about 1,073 feet, and carries about 3,260 guests, while Edge entered service in December 2018, is about 1,004 feet long and carries about 2,900. Xcel adds seven new spaces, including The Bazaar and Bora."),
  ("Which ship is better for Alaska?","Celebrity Edge. In summer 2027 she sails seven-night Alaska cruises from Seattle. Xcel sails in Europe in summer 2027."),
  ("Which ship is better for the Caribbean?","Celebrity Xcel sails seven-night Caribbean cruises from Miami from November 2026 to April 2027."),
  ("Are Celebrity Edge and Xcel good for kids?","They are built mainly for adults. Celebrity has Camp at Sea, but there are fewer kids and fewer attractions than on Royal Caribbean or Carnival."),
  ("What are the Infinite Veranda staterooms?","An Infinite Veranda is a glass-enclosed porch that opens at the top, giving more floor space than a regular balcony. Both ships have them.")],
 [article_node("Celebrity Edge vs Celebrity Xcel: Which Ship Should You Book?","A side-by-side comparison of Celebrity Edge and Celebrity Xcel: size, new venues, cabins, kids, itineraries and fares.","https://wonderlocity.com/cruises/celebrity-edge-vs-xcel/")],
 _CEL_REL,"cruise")
