# Extra store pages: About, FAQ, License. Each is the <main> content of its page;
# build.py wraps it in the same header, footer and styles as the Home page.
# URL of each page under the store. Gumroad assigns these when a page is created:
# confirm them then, and change here if they differ.
STORE = "https://herehold.gumroad.com"
URLS = {"home": STORE, "about": STORE + "/about", "faq": STORE + "/faq", "license": STORE + "/license"}

PAGES = {}

PAGES["about"] = dict(title="About Herehold", desc="The story behind Herehold, a one-person shop of calm, fillable guides for overthinking minds.", body="""
<section class="band sheen" aria-labelledby="about-h">
<img class="flor tl" src="{{floral}}" alt="">
<div class="wrap prose">
<p class="hand">I’m here. I’m holding steady.</p>
<h1 id="about-h">About Herehold</h1>
<p class="lead">Herehold makes beautifully designed, practical guides that help you quiet the mental noise, interrupt thought spirals and get back to yourself.</p>
</div>
</section>
<section class="band alt" aria-labelledby="note-h">
<svg class="bloom-mark" viewBox="0 0 36 36" aria-hidden="true"><use href="#bl"/></svg>
<div class="wrap prose">
<h2 id="note-h">A note from the founder</h2>
<p>I’m a disabled woman, and I’ve lived through more hard and traumatic things than I could ever list here. Everything inside Herehold, I learned first-hand.</p>
<p>I’m resilient, and the tools in these guides are why. They’re the ones that got me through: quieting a racing mind, separating facts from fear, setting boundaries and finding my way back to myself on the hardest days.</p>
<p>I built Herehold so you don’t have to figure it all out alone. Every guide is made to be easy to read, gentle to use and honest about what it is, with no subscription, no waiting list and no label.</p>
<p>Herehold is one person and a lot of heart. Every purchase, share and kind word helps it reach someone who needs it. Thank you for being here.</p>
<p class="sig">With care, the Herehold founder</p>
</div>
</section>
<section class="band sheen" aria-labelledby="made-h">
<svg class="bloom-mark" viewBox="0 0 36 36" aria-hidden="true"><use href="#bl"/></svg>
<div class="wrap">
<div class="head"><h2 id="made-h">How every guide is made</h2><p>So a page never feels like one more thing to manage.</p></div>
<div class="grid">
<article class="card plain"><h3>A guide vine</h3><p>A single vine runs down every page and blooms beside each step, so you always know what to read next.</p></article>
<article class="card plain"><h3>Calm corners</h3><p>Florals stay in the corners and fade inward, framing the words instead of competing with them.</p></article>
<article class="card plain"><h3>Easy on tired eyes</h3><p>Warm paper tones, dark readable text and generous spacing. Fill it in on a tablet, or print it.</p></article>
</div>
<div class="btns" style="margin-top:30px"><a class="btn" href="{{url_home}}#shop">Browse the guides</a><a class="btn ghost" href="https://herehold.gumroad.com/l/5MinuteReset">Try the free 5-Minute Reset</a></div>
</div>
</section>
""")

FAQ = [
 ("Buying and downloading", [
  ("How do I get my guide after I buy it?", "Right after checkout, Gumroad shows your download and emails you a link. Every guide is an instant digital download, so there’s nothing to wait for in the mail."),
  ("I lost my download link. How do I get it again?", "Open your <a href=\"https://gumroad.com/library\">Gumroad Library</a>, or the link in your receipt email, and download it again any time. If you checked out without an account, the receipt email has your link."),
  ("Is the 5-Minute Reset really free?", "Yes. Enter your email on the next screen and it’s yours. Downloading it doesn’t sign you up for anything else."),
  ("How do discount codes work?", "Enter the code at Gumroad checkout. If you opened a link with the code already in it, it’s applied for you."),
 ]),
 ("Using the guides", [
  ("Can I fill them in on a tablet?", "Yes. The guides are fillable PDFs: open them in a PDF app that supports form fields and type straight into the writing lines and checkboxes. Save your copy often."),
  ("Can I print them?", "Yes. Print the whole guide or only the pages you want to hold in your hands."),
  ("Is there a right order?", "No. Start wherever you feel pulled. A page can wait, and stopping halfway is still showing up."),
  ("Is a guide a replacement for therapy or medical care?", "No. Herehold guides are self-reflection tools, not therapy, diagnosis or treatment. If you’re struggling or in crisis, please reach out to a professional or a local crisis line. Still With Me lists ways to reach out on its support page."),
 ]),
 ("The shop", [
  ("What’s in the bundle?", "The Ultimate Emotional Organization Bundle has five guides: The Overthinking Survival Guide, The Life-Reset Planner, The Boundary-Setting Text Message Pack, The Self-Worth Journal and The 30-Day Personal Reset Challenge. It’s $27, instead of $50 bought separately."),
  ("Can I get a refund?", "Because every guide is an instant digital download, all sales are final. If something is wrong with your file, email me and I’ll make it right."),
  ("Can I share my guide with a friend?", "Each purchase is for one person’s personal use. If a friend would like it too, sending them the link to the shop means the world to a one-person business. See the <a href=\"{{url_license}}\">license</a> for details."),
  ("I have another question.", "Email <a href=\"mailto:herehold@herehold.com\">herehold@herehold.com</a>. I read every message."),
 ]),
]

def _faq_html():
    out = []
    for group, qs in FAQ:
        out.append(f'<h2>{group}</h2><div class="faq">')
        out += [f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qs]
        out.append('</div>')
    return '\n'.join(out)

PAGES["faq"] = dict(title="Questions · Herehold", desc="Answers about downloading, filling in and printing Herehold guides.", body="""
<section class="band sheen" aria-labelledby="faq-h">
<img class="flor tl" src="{{floral}}" alt="">
<div class="wrap prose">
<p class="hand">Good questions.</p>
<h1 id="faq-h">Questions and answers</h1>
<p class="lead">Everything about buying, downloading and using your guides. Still stuck? Email <a href="mailto:herehold@herehold.com">herehold@herehold.com</a>.</p>
</div>
</section>
<section class="band alt">
<svg class="bloom-mark" viewBox="0 0 36 36" aria-hidden="true"><use href="#bl"/></svg>
<div class="wrap prose">
""" + _faq_html() + """
</div>
</section>
""")

PAGES["license"] = dict(title="License · Herehold", desc="What you can and can’t do with a Herehold guide.", body="""
<section class="band sheen" aria-labelledby="lic-h">
<img class="flor tl" src="{{floral}}" alt="">
<div class="wrap prose">
<p class="hand">In plain words.</p>
<h1 id="lic-h">Personal use license</h1>
<p class="lead">When you buy or download a Herehold guide, it’s yours to use for your own personal growth. Here’s what that means.</p>
</div>
</section>
<section class="band alt">
<svg class="bloom-mark" viewBox="0 0 36 36" aria-hidden="true"><use href="#bl"/></svg>
<div class="wrap">
<div class="lic">
<article class="card plain yes"><h3>You can</h3><ul class="ticks">
<li><span>Fill it in on any of your own devices, as many times as you like.</span></li>
<li><span>Print copies for your own use.</span></li>
<li><span>Keep your filled-in copies forever.</span></li>
<li><span>Share a photo of a page you’ve filled in, or tell people about Herehold.</span></li>
</ul></article>
<article class="card plain no"><h3>Please don’t</h3><ul class="ticks">
<li><span>Share, forward or upload the file for others to download.</span></li>
<li><span>Resell, give away or include it in another product, free or paid.</span></li>
<li><span>Copy the designs, text or pages into your own materials.</span></li>
<li><span>Use it with clients, groups or classes without asking first.</span></li>
</ul></article>
</div>
<div class="prose" style="margin-top:34px">
<h2>Using guides with clients or groups</h2>
<p>Therapists, coaches, teachers and group leaders: if you’d like to use a guide with the people you work with, email <a href="mailto:herehold@herehold.com">herehold@herehold.com</a> and we’ll find something that works.</p>
<h2>The fine print</h2>
<p>All Herehold designs, text and pages remain the property of Herehold. Every guide is an instant digital download and all sales are final. The guides are self-reflection tools, not therapy, diagnosis or medical advice.</p>
</div>
</div>
</section>
""")
