# Build iLand Roots pages from the hand-authored index.html skeleton.
# Substitutes head meta (canonical/og:url/title/description) and <main> per page;
# header/nav/footer/pixel stay byte-identical everywhere (identical-NAP-footer gate).
import pathlib, datetime
ROOT = pathlib.Path(__file__).parent
PUB = ROOT / "public"
INDEX_HTML = (PUB / "index.html").read_text(encoding="utf-8")
S = "https://iland-roots-demo.up.railway.app"
TODAY = "2026-12-03"

INDEX_TITLE = "<title>Jamaican Kitchen on Burnham Avenue — iLand Roots, Lansing IL</title>"
INDEX_DESC = '<meta name="description" content="A Jamaican kitchen at 19289 Burnham Ave in Lansing, Illinois — jerk chicken, oxtail, curry goat, soup, catering, and delivery. Named for roots.">'
CANON_LINE = '<link rel="canonical" href="%s/">' % S
OGURL_LINE = '<meta property="og:url" content="%s/">' % S

BC = lambda items: """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
%s
  ]
}
</script>""" % (",\n".join('    { "@type": "ListItem", "position": %d, "name": "%s", "item": "%s%s" }' % (i + 1, n, S, p) for i, (n, p) in enumerate(items)))

def page_main(breadcrumb, *blocks):
    return "\n<main id=\"main\">\n" + BC(breadcrumb) + "\n" + "\n".join(blocks) + "\n</main>"

# ---------------------------------------------------------------- menu
MENU_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Menu",
  "name": "Jamaican Menu — iLand Roots",
  "url": "%s/menu",
  "inLanguage": "en",
  "hasMenuSection": [
    { "@type": "MenuSection", "name": "Island mains", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Jerk chicken", "description": "Marinated in island spices, grilled jerk-style — the anchor plate." },
      { "@type": "MenuItem", "name": "Jerk catfish", "description": "Fish, jerk-style." },
      { "@type": "MenuItem", "name": "Oxtail stew", "description": "Simmered down soft, the Sunday-kitchen classic." },
      { "@type": "MenuItem", "name": "Curry goat", "description": "The West Indian staple, rich and slow." },
      { "@type": "MenuItem", "name": "Seafood plates", "description": "Including Alfredo dishes, per the shop's Yelp listing." }
    ] },
    { "@type": "MenuSection", "name": "Every single day", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Jerk tacos & wraps", "description": "Served every day, per the NWI Times opening coverage." },
      { "@type": "MenuItem", "name": "Jamaican patties", "description": "Flaky, spiced handhelds." }
    ] },
    { "@type": "MenuSection", "name": "From the soup pot", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Vegetable soup", "description": "Meat-friendly or meat-free — ask." },
      { "@type": "MenuItem", "name": "Pumpkin soup", "description": "Island-style, simmered." },
      { "@type": "MenuItem", "name": "Red pea soup", "description": "The Friday classic, meat-free-friendly." }
    ] },
    { "@type": "MenuSection", "name": "On the side", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Rice & peas" },
      { "@type": "MenuItem", "name": "Yams" },
      { "@type": "MenuItem", "name": "Mac & cheese" }
    ] }
  ]
}
</script>""" % S

MENU_MAIN = page_main([("Home", "/"), ("Menu", "/menu")], MENU_LD, """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Menu</p>
    <p class="kicker">The menu</p>
    <h1>Everything on the counter</h1>
    <p class="lede">Plates from the opening coverage in NWI Times and The Lansing Journal, plus the shop's Yelp listing. Prices live at the counter — and the specials move with the market.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <p class="menucat">Island mains</p>
    <div class="plates">
      <div class="plate"><div><p class="pname">Jerk chicken</p><p class="pnote">Marinated in island spices, grilled jerk-style — the kitchen's anchor plate.</p></div></div>
      <div class="plate"><div><p class="pname">Jerk catfish</p><p class="pnote">Fish, jerk-style — on the opening menu, per NWI Times.</p></div></div>
      <div class="plate"><div><p class="pname">Oxtail stew</p><p class="pnote">Simmered down soft, the Sunday-kitchen classic.</p></div></div>
      <div class="plate"><div><p class="pname">Curry goat</p><p class="pnote">The West Indian staple, rich and slow.</p></div></div>
      <div class="plate"><div><p class="pname">Seafood plates</p><p class="pnote">Seasoned seafood, plus Alfredo dishes listed on the shop's Yelp page.</p></div></div>
    </div>

    <p class="menucat">Every single day</p>
    <div class="plates">
      <div class="plate"><div><p class="pname">Jerk tacos &amp; wraps</p><p class="pnote">On the menu every day, per NWI Times — jerk-spiced and fast.</p></div></div>
      <div class="plate"><div><p class="pname">Jamaican patties</p><p class="pnote">Flaky, spiced handhelds.</p></div></div>
    </div>

    <p class="menucat">From the soup pot</p>
    <div class="plates">
      <div class="plate"><div><p class="pname">Vegetable, pumpkin &amp; red pea soups</p><p class="pnote">The meat-free-friendly trio from the opening menu (NWI Times).</p></div></div>
    </div>

    <p class="menucat">On the side</p>
    <div class="plates">
      <div class="plate"><div><p class="pname">Rice &amp; peas</p><p class="pnote">The plate isn't a plate without it.</p></div></div>
      <div class="plate"><div><p class="pname">Yams</p><p class="pnote">Caramelized sweet, island-style.</p></div></div>
      <div class="plate"><div><p class="pname">Mac &amp; cheese</p><p class="pnote">Baked, the way the kitchen makes it.</p></div></div>
    </div>

    <div class="specialbox">
      <strong>Lifesaver Lunch Special</strong> — 11 a.m. to 3 p.m. Ask at the counter about the day's specials; the menu moves with the market.
    </div>

    <div class="minrow" style="margin-top:26px">
      <a href="https://iland-roots-lansing.cloveronline.com/" target="_blank" rel="noopener noreferrer">Order online</a>
      <a href="/catering-lansing">Catering the same menu</a>
      <a href="/contact">Ask a question</a>
    </div>
    <p class="srcline" style="margin-top:26px">Menu facts from The Lansing Journal (Nov 19, 2026), NWI Times opening coverage, and the shop's Yelp listing — as published, December 2026.</p>
  </div>
</section>
""")

# ---------------------------------------------------------------- catering
SERVICE_PROV = '"provider": { "@type": "Restaurant", "name": "iLand Roots", "url": "%s/", "address": { "@type": "PostalAddress", "streetAddress": "19289 Burnham Ave", "addressLocality": "Lansing", "addressRegion": "IL", "postalCode": "60438", "addressCountry": "US" } }' % S
CATER_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Jamaican catering — iLand Roots",
  "serviceType": "Catering",
  "url": "%s/catering-lansing",
  %s,
  "areaServed": "Lansing, Illinois and nearby communities",
  "description": "Jamaican catering for workplaces, churches, celebrations, and community gatherings — jerk chicken, oxtail, curry goat, and island sides cooked to your headcount."
}
</script>""" % (S, SERVICE_PROV)

CATER_MAIN = page_main([("Home", "/"), ("Catering", "/catering-lansing")], CATER_LD, """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Catering</p>
    <p class="kicker">Catering — Lansing &amp; the south suburbs</p>
    <h1>Jamaican food, cooked to your headcount</h1>
    <p class="lede">The kitchen caters workplaces, churches, celebrations, and community gatherings — the same food, made for the crowd.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="body">
      <p><strong>Who it's for.</strong> The opening coverage calls out exactly what Carline built this kitchen to feed: workplaces, churches, celebrations, and community events across Lansing and the south suburbs.</p>
      <p><strong>What you get.</strong> The spread follows the menu — jerk chicken and jerk catfish off the grill, oxtail stew and curry goat down low, rice &amp; peas, yams, mac &amp; cheese, and Jamaican patties. Tell the kitchen the date and the headcount and it will put the plate together.</p>
      <p><strong>How to book.</strong> Send a note with the event date, rough headcount, and what you're dreaming of. The kitchen answers. For anything that can wait till opening hours, come by the counter on Burnham Avenue.</p>
    </div>
    <div class="minrow" style="margin-top:24px">
      <a href="/contact">Request catering</a>
      <a href="/menu">See the menu it's built from</a>
      <a href="https://iland-roots-lansing.cloveronline.com/" target="_blank" rel="noopener noreferrer">Order online</a>
    </div>
  </div>
</section>

<section class="band darker">
  <div class="wrap">
    <div class="linkcards">
      <div class="linkcard gold">
        <h3><a href="/menu">The menu</a></h3>
        <p>Jerk chicken to oxtail — the full counter list, as published.</p>
        <a class="more" href="/menu">See the menu →</a>
      </div>
      <div class="linkcard pep">
        <h3><a href="/contact">Contact the shop</a></h3>
        <p>Date, headcount, and the spread you're dreaming of — straight to their inbox.</p>
        <a class="more" href="/contact">Send a note →</a>
      </div>
      <div class="linkcard">
        <h3><a href="/about">Our story</a></h3>
        <p>An Army Reserve culinary specialist cooking her grandmother's food for her new hometown.</p>
        <a class="more" href="/about">Read the story →</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- takeout & delivery
TAKE_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Takeout and delivery — iLand Roots",
  "serviceType": "FoodDelivery",
  "url": "%s/takeout-delivery-lansing",
  %s,
  "areaServed": "Lansing, Illinois and nearby communities",
  "description": "Order Jamaican takeout direct from the shop's Clover online ordering page, or get delivery via GrubHub, DoorDash, and Uber."
}
</script>""" % (S, SERVICE_PROV)

TAKE_MAIN = page_main([("Home", "/"), ("Takeout & delivery", "/takeout-delivery-lansing")], TAKE_LD, """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Takeout &amp; delivery</p>
    <p class="kicker">Takeout &amp; delivery</p>
    <h1>Get it home</h1>
    <p class="lede">Order direct from the shop, or through the apps. The delivery lineup, as reported by NWI Times: GrubHub, DoorDash, and Uber.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <p class="menucat">The four doors in</p>
    <div class="plates">
      <div class="plate"><div><p class="pname">Order online — direct</p><p class="pnote">The shop's Clover ordering page takes pickup and delivery orders and sends them straight to the counter.</p></div></div>
      <div class="plate"><div><p class="pname">GrubHub</p><p class="pnote">Listed for delivery in NWI Times' coverage — search "iLand Roots" there.</p></div></div>
      <div class="plate"><div><p class="pname">DoorDash</p><p class="pnote">Listed for delivery in NWI Times' coverage — search "iLand Roots" there.</p></div></div>
      <div class="plate"><div><p class="pname">Uber</p><p class="pnote">NWI Times reports the shop "delivers via GrubHub, DoorDash and Uber."</p></div></div>
    </div>

    <div class="specialbox">
      <strong>Lifesaver Lunch Special</strong> — 11 a.m. to 3 p.m., week in and week out. The counter phone is published on the shop's Google, Yelp, and Clover listings if you'd rather talk to a person.
    </div>

    <div class="ctarow" style="margin-top:26px">
      <a class="btn fill" href="https://iland-roots-lansing.cloveronline.com/" target="_blank" rel="noopener noreferrer">Order online now</a>
      <a class="btn ghost" href="/contact">Contact the shop</a>
    </div>
    <p class="srcline" style="margin-top:26px">Delivery lineup as reported by NWI Times at the opening, December 2026. App availability and delivery radius can change — check the app you're ordering from.</p>
  </div>
</section>

<section class="band paper">
  <div class="wrap">
    <div class="visitgrid">
      <div>
        <p class="kicker">Or pick it up</p>
        <h2 class="addr"><a class="dlink" href="https://www.google.com/maps/search/?api=1&amp;query=19289%20Burnham%20Ave%2C%20Lansing%2C%20IL%2060438" target="_blank" rel="noopener noreferrer">Pick up at 19289 Burnham Avenue</a></h2>
        <p class="hours-line">Mon &amp; Wed–Fri noon–7 · Sat noon–6 · Sun noon–5 · Closed Tuesdays</p>
      </div>
      <div class="mapcell">
        <iframe title="Map showing iLand Roots at 19289 Burnham Ave, Lansing, IL 60438" src="https://www.google.com/maps?q=19289%20Burnham%20Ave%2C%20Lansing%2C%20IL%2060438&amp;output=embed" width="640" height="360" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- about
ABOUT_MAIN = page_main([("Home", "/"), ("Our story", "/about")], """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Our story</p>
    <p class="kicker">Our story</p>
    <h1>Chef Carline Brown</h1>
    <p class="lede">Jamaican-born. U.S. Army Reserve. Culinary specialist. This is the kitchen she built for her new hometown.</p>
  </div>
</section>

<section class="band light story">
  <div class="wrap">
    <p class="pull">"People are saying the food tastes like my momma cooked it, which is the highest of compliments."</p>
    <cite>— Carline Brown in NWI Times' opening coverage, September 28, 2026</cite>
    <div class="body">
      <p>Carline Brown came into the restaurant business the long way: a U.S. Army Reserve culinary arts specialist and unit public affairs representative, a doctoral candidate in leadership, a newspaper columnist, an author of several books, and a singer who wrote and performs the music that plays over the dining room — including a theme song about how iLand Roots is where the flavor comes alive. Back in Jamaica she owned Canaries Entertainment Lounge. "I wanted to bring food, music and culture here," she told NWI Times. "I wanted it to be a place that will bring people together."</p>
      <p>iLand Roots opened in August 2026 at 19289 Burnham Avenue, a new, independently established business where Caribbean Kitchen once stood, licensed by the Village of Lansing in October. The dining room is decorated to evoke Jamaican landscapes — tree-stump chairs around a coffee table atop stacked tires — a setup Brown calls "like a yard with the vibe of having toes in the grass." The name reaches back: the island, the grandmother's kitchen she grew up cooking in, the neighborhood she feeds now.</p>
      <p>That's what the menu is: jerk chicken and jerk catfish off the grill, oxtail stew and curry goat down low, a soup pot running vegetable, pumpkin, and red pea all day, rice &amp; peas, yams, mac &amp; cheese, jerk tacos and wraps every day, and Jamaican patties. She also cooks in a mon au beurre butter sauce — an emulsification technique she picked up that carries the flavor "with a smoothness," she told NWI Times — and her bottled sauces, already selling, may be on shelves soon.</p>
      <p>The kitchen gives back too. On Nov. 16, iLand Roots treated the staff at Chicago's Auburn Gresham VA Clinic to soup and complimentary lunches for two physicians — an Army tradition of honoring the people who serve. In September the shop earned a No.&nbsp;2 ranking among Lansing businesses on customer reviews through BusinessRate. Cooking classes, a bigger meal-prep program, catering, and more are on the way.</p>
      <p class="srcline">Facts and quotes from The Lansing Journal (Nov 19, 2026) and NWI Times (Sept 28, 2026), plus NWI opening coverage.</p>
    </div>
  </div>
</section>

<section class="band paper">
  <div class="wrap">
    <p class="kicker">In the news</p>
    <h2>Read the coverage</h2>
    <div class="minrow" style="margin-top:18px">
      <a href="https://thelansingjournal.org/2026-11-19/from-military-service-to-community-service-army-reserve-soldier-carline-brown-brings-jamaican-roots-to-lansing/" target="_blank" rel="noopener noreferrer">The Lansing Journal — from military service to community service</a>
      <a href="https://nwitimes.com/news/local/business/article_4f628a01-4201-4c14-b7e7-cdb7c769c0c0.html" target="_blank" rel="noopener noreferrer">NWI Times — iLand Roots opens in Lansing</a>
      <a href="https://thelansingjournal.org/2026-11-30/new-lansing-businesses-in-october-2026-jamaican-restaurant-mental-health-services/" target="_blank" rel="noopener noreferrer">The Lansing Journal — new Lansing businesses, October 2026</a>
    </div>
    <div class="ctarow" style="margin-top:24px">
      <a class="btn fill" href="/menu">See the menu</a>
      <a class="btn ghost" href="/contact">Contact the shop</a>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- contact
CONTACT_MAIN = page_main([("Home", "/"), ("Contact", "/contact")], """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Contact</p>
    <p class="kicker">Contact &amp; hours</p>
    <h1>Talk to the kitchen</h1>
    <p class="lede">Send a note — it goes straight to iLand Roots. Prefer a person? The counter's number is on the shop's Google, Yelp, and Clover listings.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="contactgrid">
      <div>
        <form class="contact-form" action="/contact" method="post">
          <div class="frow"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="frow"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="frow"><label for="f-message">Your message</label><textarea id="f-message" name="message" required placeholder="Catering date and headcount, a question about the menu, or just hello."></textarea></div>
          <button class="btn" type="submit">Send a note</button>
          <p class="formnote">This form goes straight to the iLand Roots inbox. We answer when we can — usually the same day we're open.</p>
        </form>
      </div>
      <div class="contactinfo">
        <h2>Find the shop</h2>
        <p class="addr"><a class="dlink" href="https://www.google.com/maps/search/?api=1&amp;query=19289%20Burnham%20Ave%2C%20Lansing%2C%20IL%2060438" target="_blank" rel="noopener noreferrer">19289 Burnham Ave<br>Lansing, IL 60438</a></p>
        <p class="info-hours"><strong>Open</strong><span>Mon &amp; Wed–Fri · noon–7 p.m.</span><span>Sat · noon–6 p.m.</span><span>Sun · noon–5 p.m.</span><span>Closed Tuesdays</span></p>
        <p class="info-order"><a href="https://iland-roots-lansing.cloveronline.com/" target="_blank" rel="noopener noreferrer">Order online — Clover</a></p>
        <p class="info-ig"><a href="https://www.instagram.com/ilandroots/" target="_blank" rel="noopener noreferrer">@ilandroots on Instagram</a></p>
        <p class="info-note">Hours from the shop's Clover ordering page (December 2026). The counter phone is published on the shop's Google, Yelp, and Clover listings.</p>
      </div>
    </div>
  </div>
</section>

<section class="band paper">
  <div class="wrap">
    <div class="visitgrid">
      <div>
        <p class="kicker">Getting here</p>
        <h2>Burnham Avenue, Lansing</h2>
        <p class="visitnote">Right on Burnham Avenue — the pin below lands you at the front door. Monday and Wednesday–Friday to 7, Saturday to 6, Sunday to 5, closed Tuesdays.</p>
        <div class="ctarow" style="margin-top:16px"><a class="btn fill" href="https://www.google.com/maps/search/?api=1&amp;query=19289%20Burnham%20Ave%2C%20Lansing%2C%20IL%2060438" target="_blank" rel="noopener noreferrer">Get directions</a></div>
      </div>
      <div class="mapcell">
        <iframe title="Map showing iLand Roots at 19289 Burnham Ave, Lansing, IL 60438" src="https://www.google.com/maps?q=19289%20Burnham%20Ave%2C%20Lansing%2C%20IL%2060438&amp;output=embed" width="640" height="360" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
  </div>
</section>

<section class="band light faq">
  <div class="wrap">
    <div class="bandhead">
      <p class="kicker">Good to know</p>
      <h2>Questions the counter hears most</h2>
    </div>
    <details open><summary>When are you open?</summary><p>Monday and Wednesday–Friday from noon to 7 p.m., Saturday noon to 6, Sunday noon to 5. Closed Tuesdays. Hours are from the shop's Clover ordering page as of December 2026.</p></details>
    <details><summary>Do you cater?</summary><p>Yes — workplaces, churches, celebrations, and community gatherings across Lansing and the south suburbs. Send the date and headcount through the form above and the kitchen will answer.</p></details>
    <details><summary>Can I order delivery?</summary><p>Order direct through the shop's Clover ordering page, or get delivery via GrubHub, DoorDash, and Uber, as reported by NWI Times. See the <a href="/takeout-delivery-lansing">takeout &amp; delivery page</a>.</p></details>
    <details><summary>Is there vegetarian food?</summary><p>The soup pot runs vegetable, pumpkin, and red pea — meat-free-friendly — and the sides (rice &amp; peas, yams, mac &amp; cheese) are meat-free too. Ask at the counter about the day's specials.</p></details>
    <details><summary>Where can I read the full menu?</summary><p>Right here — <a href="/menu">the menu page</a> lists what the press coverage and the shop's listings published. Prices live at the counter.</p></details>
  </div>
</section>
""")

# ---------------------------------------------------------------- privacy
PRIVACY_MAIN = page_main([("Home", "/"), ("Privacy", "/privacy")], """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Privacy</p>
    <p class="kicker">Privacy</p>
    <h1>Plain-language privacy</h1>
    <p class="lede">This site collects as little as possible. Here is everything it does.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="body">
      <p><strong>What we do with messages.</strong> The contact form sends your name, email, and message straight to the iLand Roots inbox so the shop can answer you. The message is not sold, not shared, and not used for anything else.</p>
      <p><strong>No tracking cookies.</strong> This site drops no advertising cookies and runs no third-party analytics scripts. Nothing is loaded from ad networks.</p>
      <p><strong>Google Maps.</strong> The embedded map loads from Google, so Google receives standard technical data (your IP address, browser type) when the map displays. See <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google's privacy policy</a> and <a href="https://policies.google.com/terms" target="_blank" rel="noopener noreferrer">terms</a>.</p>
      <p><strong>Questions.</strong> Use the <a href="/contact">contact form</a> and your question reaches the same inbox.</p>
      <p class="srcline">This page describes this site (December 2026). It is not legal advice.</p>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- thanks / 404
THANKS_MAIN = page_main([("Home", "/")], """
<section class="utilhero">
  <div class="utilwrap">
    <p class="kicker">Note received</p>
    <h1>Your note reached the kitchen.</h1>
    <p class="lede">Thanks for writing — iLand Roots will get back to you. The counter is open Monday and Wednesday–Friday from noon, Saturday from noon, Sunday from noon; closed Tuesdays.</p>
    <div class="ctarow">
      <a class="btn fill" href="https://iland-roots-lansing.cloveronline.com/" target="_blank" rel="noopener noreferrer">Order online</a>
      <a class="btn ghost" href="/">Back to the home page</a>
    </div>
  </div>
</section>
""")

FOF_MAIN = page_main([("Home", "/")], """
<section class="utilhero">
  <div class="utilwrap">
    <p class="kicker">Error 404</p>
    <h1>That plate isn't on the menu.</h1>
    <p class="lede">The page you asked for isn't here. The menu, the story, and the contact form all are.</p>
    <div class="ctarow">
      <a class="btn fill" href="/">Back to the home page</a>
      <a class="btn ghost" href="/menu">See the menu</a>
    </div>
  </div>
</section>
""")

PAGES = {
    "menu.html": dict(title="Jamaican Menu — iLand Roots, Lansing IL", desc="Island mains, jerk tacos and wraps every day, soup, patties, and sides — the published counter menu of iLand Roots in Lansing, Illinois.", canon=S + "/menu/", ogurl=S + "/menu/", main=MENU_MAIN),
    "catering-lansing.html": dict(title="Jamaican Catering — iLand Roots, Lansing IL", desc="Jamaican catering for workplaces, churches, celebrations, and community gatherings across Lansing and the south suburbs.", canon=S + "/catering-lansing/", ogurl=S + "/catering-lansing/", main=CATER_MAIN),
    "takeout-delivery-lansing.html": dict(title="Takeout & Delivery — iLand Roots, Lansing IL", desc="Order Jamaican takeout direct from the shop's Clover page, or get delivery through Grubhub, DoorDash, and Uber Eats.", canon=S + "/takeout-delivery-lansing/", ogurl=S + "/takeout-delivery-lansing/", main=TAKE_MAIN),
    "about.html": dict(title="Our Story — Chef Carline Brown, iLand Roots, Lansing IL", desc="Jamaican-born, U.S. Army Reserve culinary specialist Carline Brown built iLand Roots in Lansing — its menu, its room, and its reason.", canon=S + "/about/", ogurl=S + "/about/", main=ABOUT_MAIN),
    "contact.html": dict(title="Contact & Hours — iLand Roots, Lansing IL", desc="Contact iLand Roots at 19289 Burnham Ave, Lansing, IL — hours, map, online ordering, and the questions the counter hears most.", canon=S + "/contact/", ogurl=S + "/contact/", main=CONTACT_MAIN),
    "privacy.html": dict(title="Privacy — iLand Roots, Lansing IL", desc="Plain-language privacy for the iLand Roots site: what the contact form collects and what it never does.", canon=S + "/privacy/", ogurl=S + "/privacy/", main=PRIVACY_MAIN),
    "404.html": dict(title="Page Not Found — iLand Roots, Lansing IL", desc="The page you asked for isn't on the iLand Roots site. The menu, the story, and the contact form are.", canon=S + "/404", ogurl=S + "/404", main=FOF_MAIN),
    "thanks.html": dict(title="Note Received — iLand Roots, Lansing IL", desc="Your note reached the iLand Roots kitchen. Hours, ordering, and directions while you wait.", canon=S + "/thanks", ogurl=S + "/thanks", main=THANKS_MAIN),
}

for fname, spec in PAGES.items():
    doc = INDEX_HTML.replace(CANON_LINE, '<link rel="canonical" href="%s">' % spec["canon"])
    doc = doc.replace(OGURL_LINE, '<meta property="og:url" content="%s">' % spec["ogurl"])
    doc = doc.replace(INDEX_TITLE, "<title>%s</title>" % spec["title"])
    doc = doc.replace(INDEX_DESC, '<meta name="description" content="%s">' % spec["desc"])
    pre, rest = doc.split("<main id=\"main\">", 1)
    _, post = rest.split("</main>", 1)
    doc = pre + spec["main"] + post
    (PUB / fname).write_text(doc, encoding="utf-8")
    print("wrote", fname, len(doc), "bytes")

(PUB / "robots.txt").write_text("""# iLand Roots demo host — preview only, never index
User-agent: *
Disallow: /
Host: iland-roots-demo.up.railway.app
Sitemap: %s/sitemap.xml
""" % S, encoding="utf-8")
print("wrote robots.txt")

urls = ["", "/menu", "/catering-lansing", "/takeout-delivery-lansing", "/about", "/contact", "/privacy"]
(PUB / "sitemap.xml").write_text("""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
%s
</urlset>
""" % "\n".join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (S, (u + "/" if u == "" else u), TODAY) for u in urls), encoding="utf-8")
print("wrote sitemap.xml")
