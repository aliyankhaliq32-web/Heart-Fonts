"""Build the Heart Fonts site pages.

Regenerates the About, Contact, Privacy Policy, Terms, Disclaimer and 404 pages,
the blog (blog/index.html and one page per post), the shared header and footer
on index.html, and sitemap.xml.

Usage (from the project folder):
    python3 scripts/build_pages.py

To add a blog post: write it as a Markdown file in the project folder, add an
entry for it to POSTS below, then run the script.
"""
import pathlib, re, sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
EMAIL = "contact@heartfonts.pro"
UPDATED = "December 15, 2026"

HEADER = """  <header class="site-header">
    <div class="wrap header-inner">
      <a href="{logo}" class="logo">Heart Fonts <span aria-hidden="true">♡</span></a>
      <nav class="nav">
        <a href="{h}#generator">Generator</a>
        <a href="{b}blog/">Blog</a>
        <a href="{h}#symbols">Symbols</a>
        <a href="{h}#guide">Guide</a>
        <a href="{h}#faq">FAQ</a>
      </nav>
    </div>
  </header>"""

FOOTER = """  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <a href="{logo}" class="logo">Heart Fonts <span aria-hidden="true">♡</span></a>
        <p>Free heart font generator. Type once, then copy cute, romantic, and aesthetic heart text anywhere.</p>
      </div>
      <nav class="footer-col" aria-label="Tools">
        <p class="footer-title">Tools</p>
        <ul>
          <li><a href="{h}#generator">Heart Font Generator</a></li>
          <li><a href="{h}#symbols">Heart Symbols</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Learn">
        <p class="footer-title">Learn</p>
        <ul>
          <li><a href="{h}#guide">Heart Fonts Guide</a></li>
          <li><a href="{h}#faq">FAQ</a></li>
          <li><a href="{b}blog/">Blog</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Company">
        <p class="footer-title">Company</p>
        <ul>
          <li><a href="{b}about.html">About Us</a></li>
          <li><a href="{b}contact.html">Contact Us</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Legal">
        <p class="footer-title">Legal</p>
        <ul>
          <li><a href="{b}privacy-policy.html">Privacy Policy</a></li>
          <li><a href="{b}terms.html">Terms of Use</a></li>
          <li><a href="{b}disclaimer.html">Disclaimer</a></li>
        </ul>
      </nav>
    </div>
    <div class="wrap footer-bottom">
      <p>© 2026 Heart Fonts. All rights reserved.</p>
      <p>Heart Fonts is not affiliated with Instagram, TikTok, WhatsApp, or any other platform mentioned on this site.</p>
    </div>
  </footer>"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Heart Fonts</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://heartfonts.pro/{slug}">
  {robots}<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>💗</text></svg>">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{base}css/style.css">
</head>
<body>
"""

PAGES = {}

PAGES["about.html"] = ("About Us", "Learn about Heart Fonts, a free tool for turning ordinary text into cute, romantic, and aesthetic heart fonts you can copy and paste.", f"""
<h1>About Us</h1>
<p class="page-lead">Heart Fonts is a free tool that turns your words into heart-decorated text you can copy and paste anywhere.</p>

<h2>What we do</h2>
<p>We built Heart Fonts for anyone who wants their name, bio, or message to feel a little warmer. Type a word, and the <a href="./#generator">heart font generator</a> instantly shows it in dozens of styles: cute, romantic, bold, aesthetic, kawaii, and fancy. One tap copies your favorite, ready to paste into Instagram, TikTok, WhatsApp, Discord, or wherever you like.</p>
<p>We also keep a collection of <a href="./#symbols">heart symbols</a> and a <a href="./#guide">guide to heart fonts</a> that explains how they work and how to use them well.</p>

<h2>How it works</h2>
<p>Heart "fonts" aren't fonts in the usual sense. They're made from Unicode characters: styled letters such as 𝓪, 𝐚, and ⓐ, plus symbols like ♡ and ❤ that phones and computers already know how to display. Our generator swaps your letters for these characters and adds hearts and decorations around them.</p>
<p>Everything happens in your own browser. The text you type isn't sent to us or stored anywhere.</p>

<h2>What we believe</h2>
<ul>
  <li><strong>Free and simple.</strong> No sign-up, no downloads, no limits.</li>
  <li><strong>Private by design.</strong> Your text stays on your device. See our <a href="privacy-policy.html">Privacy Policy</a>.</li>
  <li><strong>Readable first.</strong> We encourage using hearts as a finishing touch, and keeping important information in plain text so everyone can read it.</li>
</ul>

<h2>Get in touch</h2>
<p>Have an idea for a new style, found a bug, or just want to say hi? Visit our <a href="contact.html">Contact Us</a> page. ♡</p>
""")

PAGES["contact.html"] = ("Contact Us", "Contact Heart Fonts with questions, feedback, style suggestions, or bug reports.", f"""
<h1>Contact Us</h1>
<p class="page-lead">We'd love to hear from you. Send us your questions, ideas, and feedback.</p>

<div class="contact-card">
  <p class="contact-label">Email us at</p>
  <p class="contact-email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>

<h2>What you can contact us about</h2>
<ul>
  <li><strong>Style suggestions.</strong> Want a heart style that isn't in the generator yet? Tell us.</li>
  <li><strong>Bug reports.</strong> If a style looks wrong or the copy button doesn't work, let us know which device, browser, and app you're using.</li>
  <li><strong>Feedback.</strong> Anything that would make Heart Fonts easier or more fun to use.</li>
  <li><strong>Privacy or legal questions.</strong> Questions about our <a href="privacy-policy.html">Privacy Policy</a> or <a href="terms.html">Terms of Use</a>.</li>
  <li><strong>Business inquiries.</strong> Partnerships and other opportunities.</li>
</ul>

<h2>Before you write</h2>
<p>If a heart font shows up as boxes (□) or question marks, the app or device you pasted it into probably doesn't support that character. Try a simpler style or a common heart like ♥. Our <a href="./#faq">FAQ</a> answers this and other common questions.</p>
""")

PAGES["privacy-policy.html"] = ("Privacy Policy", "How Heart Fonts handles your information. The text you type stays in your browser and is never sent to us.", f"""
<h1>Privacy Policy</h1>
<p class="page-meta">Last updated: {UPDATED}</p>
<p class="page-lead">Your privacy matters to us. This policy explains what information is and isn't collected when you use Heart Fonts (heartfonts.pro).</p>

<h2>The short version</h2>
<ul>
  <li>We don't ask you to create an account or give us personal information.</li>
  <li>The text you type into the generator stays in your browser. It is never sent to us or stored.</li>
  <li>We don't use advertising or analytics cookies.</li>
</ul>

<h2>Text you type</h2>
<p>The heart font generator runs entirely in your web browser. When you type text, the styles are created on your own device. Your text is not sent to our servers, saved, or shared with anyone.</p>

<h2>Clipboard</h2>
<p>When you click a <strong>Copy</strong> button, the site places the selected text on your device's clipboard. The site only writes to the clipboard when you click a copy button. It never reads what is already on your clipboard.</p>

<h2>Information collected automatically</h2>
<p>Like almost every website, our hosting provider automatically receives basic technical information when your browser requests a page. This can include your IP address, browser type, device type, the page you visited, and the time of the request. This information is used to deliver the site, keep it secure, and fix problems. We do not use it to identify you personally.</p>

<h2>Third-party services</h2>
<ul>
  <li><strong>Hosting.</strong> The site is hosted by a third-party hosting provider, which processes the technical request information described above.</li>
  <li><strong>Google Fonts.</strong> We load our typeface from Google Fonts. When a page loads, your browser connects to Google's servers, which may receive your IP address. You can read <a href="https://policies.google.com/privacy" rel="noopener" target="_blank">Google's Privacy Policy</a> for details.</li>
</ul>

<h2>Cookies</h2>
<p>Heart Fonts does not set advertising or analytics cookies. If we add analytics or advertising in the future, we will update this policy before doing so and explain what is collected.</p>

<h2>Links to other websites</h2>
<p>Our pages may link to other websites. We are not responsible for the privacy practices of those sites, and we encourage you to read their policies.</p>

<h2>Children's privacy</h2>
<p>Heart Fonts does not knowingly collect personal information from anyone, including children under 13.</p>

<h2>Changes to this policy</h2>
<p>We may update this policy from time to time. When we do, we'll change the "Last updated" date at the top of this page.</p>

<h2>Contact</h2>
<p>If you have questions about this Privacy Policy, email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""")

PAGES["terms.html"] = ("Terms of Use", "The terms that apply when you use Heart Fonts and its free heart font generator.", f"""
<h1>Terms of Use</h1>
<p class="page-meta">Last updated: {UPDATED}</p>
<p class="page-lead">By using Heart Fonts (heartfonts.pro), you agree to these terms. If you don't agree, please don't use the site.</p>

<h2>Using the generator</h2>
<p>Heart Fonts is a free tool for creating decorative text. You may use the text you create for personal or commercial purposes, such as bios, captions, messages, and designs. The styled letters and heart symbols are standard Unicode characters, and nobody owns them.</p>

<h2>Your content</h2>
<p>You are responsible for the text you create and where you use it. Please don't use the site to create content that is illegal, hateful, harassing, or that infringes on someone else's rights. When you paste text into another platform, that platform's own rules apply.</p>

<h2>Our content</h2>
<p>The website's design, code, articles, and other original content belong to Heart Fonts. You may link to our pages and share them, but please don't copy the site or its articles and publish them as your own.</p>

<h2>Availability</h2>
<p>We work to keep the site running and accurate, but we can't promise it will always be available, error-free, or that every style will display correctly on every device or app.</p>

<h2>No warranty</h2>
<p>The site is provided "as is" and "as available", without warranties of any kind, either express or implied.</p>

<h2>Limitation of liability</h2>
<p>To the fullest extent allowed by law, Heart Fonts is not liable for any indirect, incidental, or consequential damages arising from your use of the site, including text that doesn't display as expected on another platform.</p>

<h2>Links to other websites</h2>
<p>We may link to websites we don't control. We aren't responsible for their content or practices.</p>

<h2>Changes to these terms</h2>
<p>We may update these terms from time to time. Continued use of the site after changes are posted means you accept the updated terms.</p>

<h2>Contact</h2>
<p>Questions about these terms? Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""")

PAGES["disclaimer.html"] = ("Disclaimer", "Important information about how heart fonts display across devices and our relationship with the platforms mentioned on Heart Fonts.", f"""
<h1>Disclaimer</h1>
<p class="page-meta">Last updated: {UPDATED}</p>

<h2>General information</h2>
<p>The content on Heart Fonts (heartfonts.pro) is provided for general information and entertainment. We try to keep it accurate and up to date, but we make no guarantees about its completeness or accuracy.</p>

<h2>Display and compatibility</h2>
<p>Heart fonts are made from Unicode characters. How they look depends on your device, operating system, browser, and the app you paste them into. Some characters may appear differently, or show up as empty boxes (□), on certain devices or platforms. Always preview your text before posting or saving it.</p>

<h2>Platform rules</h2>
<p>Some platforms limit which characters can be used, especially in usernames. It is your responsibility to check the rules of the platform where you use heart fonts.</p>

<h2>Accessibility</h2>
<p>Screen readers and search engines may not read styled Unicode letters as normal text. We recommend keeping important information, such as names, contact details, and links, in plain text.</p>

<h2>No affiliation</h2>
<p>Heart Fonts is an independent website. We are not affiliated with, endorsed by, or sponsored by Instagram, TikTok, WhatsApp, Facebook, Discord, X (Twitter), Telegram, Pinterest, or any other platform or company mentioned on this site. All product names and trademarks belong to their respective owners.</p>

<h2>External links</h2>
<p>Links to other websites are provided for convenience. We don't control those sites and aren't responsible for their content.</p>

<h2>Contact</h2>
<p>If you have questions about this disclaimer, email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""")

PAGES["404.html"] = ("Page Not Found", "The page you were looking for could not be found.", """
<div class="not-found">
  <p class="not-found-icon" aria-hidden="true">💔</p>
  <h1>Page not found</h1>
  <p class="page-lead">Sorry, we couldn't find that page. It may have moved, or the link may be wrong.</p>
  <p><a class="btn" href="./">Go to the heart font generator ♡</a></p>
</div>
""")

import html as _html, json

def render(slug, title, desc, body, h, b, logo, extra_head="", noindex=False, canonical=True, css_base=""):
    head = HEAD.format(title=title, desc=desc, slug=slug, base=css_base,
                       robots='<meta name="robots" content="noindex">\n  ' if noindex else "")
    if not canonical:
        head = re.sub(r'  <link rel="canonical"[^\n]*\n', "", head)
    if extra_head:
        head = head.replace("</head>", extra_head + "\n</head>")
    return (head + HEADER.format(h=h, b=b, logo=logo)
            + '\n\n  <main class="page">\n    <div class="wrap narrow">' + body.rstrip()
            + "\n    </div>\n  </main>\n\n" + FOOTER.format(h=h, b=b, logo=logo) + "\n</body>\n</html>\n")

for slug, (title, desc, body) in PAGES.items():
    if slug == "404.html":
        # 404 can be served at any URL depth, so every link is absolute.
        body = body.replace('href="./"', 'href="/"')
        out = render(slug, title, desc, body, h="/", b="/", logo="/", noindex=True, canonical=False, css_base="/")
    else:
        out = render(slug, title, desc, body, h="./", b="", logo="./")
    (ROOT / slug).write_text(out, encoding="utf-8")
    print("wrote", slug)

# ---------- Blog ----------
def inline(t):
    t = _html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    def link(m):
        url = m.group(2)
        if url.rstrip("/") == "https://heartfonts.pro":
            url = "../"
        return f'<a href="{url}">{m.group(1)}</a>'
    return re.sub(r"\[(.+?)\]\((.+?)\)", link, t)

def md_to_html(md):
    lines = md.splitlines()
    out, para, lst = [], [], None
    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
        if lst:
            out.append(f"<{lst[0]}>" + "".join(f"<li>{inline(i)}</li>" for i in lst[1]) + f"</{lst[0]}>"); lst = None
    title = None
    for ln in lines:
        s = ln.strip()
        if not s:
            flush(); continue
        m = re.match(r"(#{1,3}) (.*)", s)
        if m:
            flush()
            lvl = len(m.group(1))
            if lvl == 1:
                title = m.group(2)
            else:
                out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            continue
        m = re.match(r"- (.*)", s)
        if m:
            if para: flush()
            if not lst or lst[0] != "ul": flush(); lst = ("ul", [])
            lst[1].append(m.group(1)); continue
        m = re.match(r"\d+\. (.*)", s)
        if m:
            if para: flush()
            if not lst or lst[0] != "ol": flush(); lst = ("ol", [])
            lst[1].append(m.group(1)); continue
        if lst: flush()
        para.append(s)
    flush()
    return title, "\n".join(out)

POSTS = [
    {
        "src": "understanding-heart-fonts.md",
        "slug": "understanding-heart-fonts.html",
        "date": "2026-12-15",
        "date_text": "December 15, 2026",
        "excerpt": "What heart fonts are, how they work, the most popular styles, and where to use them, plus common mistakes to avoid.",
    },
]

(ROOT / "blog").mkdir(exist_ok=True)
cards = []
for post in POSTS:
    md = (ROOT / post["src"]).read_text(encoding="utf-8")
    title, body_html = md_to_html(md)
    words = len(re.findall(r"\w+", md))
    mins = max(1, round(words / 220))
    post["title"], post["mins"] = title, mins
    ld = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": title, "description": post["excerpt"],
        "datePublished": post["date"], "dateModified": post["date"],
        "author": {"@type": "Organization", "name": "Heart Fonts"},
        "publisher": {"@type": "Organization", "name": "Heart Fonts"},
        "mainEntityOfPage": f"https://heartfonts.pro/blog/{post['slug']}",
    }
    extra = '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    body = f"""
<p class="breadcrumb"><a href="./">← All posts</a></p>
<article class="post">
  <h1>{_html.escape(title)}</h1>
  <p class="page-meta"><time datetime="{post['date']}">{post['date_text']}</time> · {mins} min read · By Heart Fonts</p>
  <div class="post-body">
{body_html}
  </div>
</article>
<aside class="post-cta">
  <p class="post-cta-title">Try it yourself ♡</p>
  <p>Type your name or a word and copy it in dozens of heart styles.</p>
  <p><a class="btn" href="../#generator">Open the heart font generator</a></p>
</aside>
"""
    out = render("blog/" + post["slug"], title, post["excerpt"], body,
                 h="../", b="../", logo="../", extra_head=extra, css_base="../")
    (ROOT / "blog" / post["slug"]).write_text(out, encoding="utf-8")
    print("wrote blog/" + post["slug"])
    cards.append(f"""  <li class="post-card">
    <p class="page-meta"><time datetime="{post['date']}">{post['date_text']}</time> · {mins} min read</p>
    <h2><a href="{post['slug']}">{_html.escape(title)}</a></h2>
    <p>{_html.escape(post['excerpt'])}</p>
    <a class="read-more" href="{post['slug']}" aria-label="Read {_html.escape(title)}">Read more →</a>
  </li>""")

blog_body = f"""
<h1>Heart Fonts Blog</h1>
<p class="page-lead">Tips, ideas, and guides for decorating your text with hearts.</p>
<ul class="post-list">
{chr(10).join(cards)}
</ul>
"""
(ROOT / "blog" / "index.html").write_text(
    render("blog/", "Blog", "Tips, ideas, and guides for using heart fonts and heart symbols in your bios, captions, and messages.",
           blog_body, h="../", b="../", logo="../", css_base="../"), encoding="utf-8")
print("wrote blog/index.html")

# ---------- Homepage header + footer ----------
index = ROOT / "index.html"
src = index.read_text(encoding="utf-8")
src, n1 = re.subn(r'  <header class="site-header">.*?</header>', HEADER.format(h="", b="", logo="./"), src, flags=re.S)
src, n2 = re.subn(r'  <footer class="site-footer">.*?</footer>', FOOTER.format(h="", b="", logo="./"), src, flags=re.S)
assert n1 == 1 and n2 == 1
index.write_text(src, encoding="utf-8")
print("updated index.html header + footer")

# ---------- Sitemap ----------
pages = ["", "blog/"] + ["blog/" + p["slug"] for p in POSTS] + ["about.html", "contact.html", "privacy-policy.html", "terms.html", "disclaimer.html"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sm += [f"  <url><loc>https://heartfonts.pro/{p}</loc><lastmod>2026-12-15</lastmod></url>" for p in pages]
sm.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
print("wrote sitemap.xml")
