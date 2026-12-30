"""Build the Heart Fonts site pages.

Regenerates the About, Contact, Privacy Policy, Terms, Disclaimer and 404 pages,
the blog (blog/index.html and one page per post), the shared header and footer
on index.html, and sitemap.xml.

Usage (from the project folder):
    python3 scripts/build_pages.py

To add a blog post: write it as a Markdown file in the project folder, add an
entry for it to POSTS below, then run the script.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
EMAIL = "contact@heartfonts.app"
UPDATED = "December 15, 2026"

def _active(k, active):
    return ' class="is-active" aria-current="page"' if k == active else ""

MEGA_TOOLS = [
    ("heart-symbols", "Heart Symbols", "Hearts to copy and paste"),
    ("heart-text-art", "Heart Text Art", "Big hearts made of emojis"),
    ("heart-bio-generator", "Heart Bio Generator", "Bios with your name"),
    ("heart-name-decorator", "Heart Name Decorator", "Your name in heart frames"),
    ("heart-divider-maker", "Heart Divider Maker", "Lines for posts and bios"),
    ("bio-character-counter", "Bio Character Counter", "Check if your bio fits"),
    ("love-letter-generator", "Love Letter Generator", "Short letters with both names"),
    ("heart-emoji-meanings", "Heart Emoji Meanings", "What each heart color means"),
    ("love-calculator", "Love Calculator", "A just-for-fun love score"),
    ("couple-name-generator", "Couple Name Generator", "Blend two names together"),
    ("heart-username-generator", "Heart Username Generator", "Cute names with hearts"),
    ("heart-caption-generator", "Heart Caption Generator", "Captions for every moment"),
    ("heart-text-repeater", "Heart Text Repeater", "Repeat hearts or words"),
    ("heart-text-frame", "Heart Text Frame", "Put your text in a heart border"),
    ("love-quotes", "Love Quotes", "Short quotes with hearts"),
    ("relationship-day-counter", "Relationship Day Counter", "Count your days together"),
]

def _mega_cards(b):
    return "\n".join(
        f'                <a class="mega-card" href="{b}tools/{slug}.html">'
        f'<span class="mega-img"><img src="{b}images/tools/{slug}.jpg" alt="" width="600" height="400" loading="lazy"></span>'
        f'<span class="mega-text"><span class="mega-title">{name}</span><span class="mega-sub">{sub}</span></span></a>'
        for slug, name, sub in MEGA_TOOLS)

def header_html(h, b, logo, active=""):
    a = lambda k: _active(k, active)
    return f"""  <header class="site-header">
    <div class="wrap header-inner">
      <a href="{logo}" class="brand" aria-label="Heart Fonts home">
        <svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true">
          <defs><linearGradient id="hf-grad-h" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a8566f"/><stop offset="1" stop-color="#5e3354"/></linearGradient></defs>
          <rect width="48" height="48" rx="12" fill="url(#hf-grad-h)"/>
          <path d="M24 36s-11-6.6-11-14.2C13 17.5 16 15 19.2 15c2.1 0 3.8 1.1 4.8 2.8 1-1.7 2.7-2.8 4.8-2.8 3.2 0 6.2 2.5 6.2 6.8C35 29.4 24 36 24 36z" fill="#fff"/>
        </svg>
        <span class="brand-text"><span class="brand-name">HEART FONTS</span><span class="brand-sub">GENERATOR</span></span>
      </a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
      <div class="site-menu" id="site-menu">
        <nav class="nav" aria-label="Main">
          <a href="{logo}"{a("home")}>Home</a>
          <a href="{b}blog/"{a("blog")}>Blog</a>
          <a href="{b}about.html"{a("about")}>About</a>
          <a href="{b}faq.html"{a("faq")}>FAQ</a>
          <a href="{b}contact.html"{a("contact")}>Contact</a>
          <div class="dropdown">
            <button class="dropdown-toggle" type="button" aria-expanded="false">Tools
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </button>
            <div class="dropdown-menu mega">
              <div class="mega-grid">
{_mega_cards(b)}
              </div>
              <div class="mega-foot">
                <a class="cta-btn" href="{h}#generator"><span aria-hidden="true">♡</span> Open heart font generator</a>
                <a class="mega-all" href="{b}tools/">See all {len(MEGA_TOOLS)} heart tools →</a>
              </div>
            </div>
          </div>
        </nav>
        <div class="header-actions">
          <a class="cta-btn" href="{h}#generator">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.8 4.9L19 9.7l-5.2 1.8L12 16.4l-1.8-4.9L5 9.7l5.2-1.8zM19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9zM5 15l.7 1.6 1.6.7-1.6.7L5 19.6l-.7-1.6-1.6-.7 1.6-.7z" fill="currentColor"/></svg>
            Generate Hearts
          </a>
        </div>
      </div>
      <form class="site-search" id="site-search" role="search" data-base="{b}" autocomplete="off">
        <svg class="search-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
        <input type="search" placeholder="Search…" aria-label="Search Heart Fonts" aria-controls="search-panel" maxlength="60">
        <div class="search-panel" id="search-panel" hidden></div>
      </form>
      <button class="search-toggle" type="button" aria-expanded="false" aria-controls="site-search" aria-label="Open search">
        <svg class="search-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
      </button>
      <button class="theme-toggle" type="button" role="switch" aria-checked="false" aria-label="Dark mode" title="Light / dark mode">
        <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </div>
  </header>"""



# Social media links shown in the footer. Replace "#" with your profile URLs.
SOCIAL = [
    ("Facebook", "https://www.facebook.com/profile.php?id=61597668898235", "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"),
    ("Instagram", "https://www.instagram.com/heartfonts3/", "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"),
    ("TikTok", "#", "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"),
    ("Pinterest", "#", "M12.017 0C5.396 0 .029 5.367.029 11.987c0 5.079 3.158 9.417 7.618 11.162-.105-.949-.199-2.403.041-3.439.219-.937 1.406-5.957 1.406-5.957s-.359-.72-.359-1.781c0-1.663.967-2.911 2.168-2.911 1.024 0 1.518.769 1.518 1.688 0 1.029-.653 2.567-.992 3.992-.285 1.193.6 2.165 1.775 2.165 2.128 0 3.768-2.245 3.768-5.487 0-2.861-2.063-4.869-5.008-4.869-3.41 0-5.409 2.562-5.409 5.199 0 1.033.394 2.143.889 2.741.099.12.112.225.085.345-.09.375-.293 1.199-.334 1.363-.053.225-.172.271-.401.165-1.495-.69-2.433-2.878-2.433-4.646 0-3.776 2.748-7.252 7.92-7.252 4.158 0 7.392 2.967 7.392 6.923 0 4.135-2.607 7.462-6.233 7.462-1.214 0-2.354-.629-2.758-1.379l-.749 2.848c-.269 1.045-1.004 2.352-1.498 3.146 1.123.345 2.306.535 3.55.535 6.607 0 11.985-5.365 11.985-11.987C23.97 5.39 18.592.026 11.985.026L12.017 0z"),
    ("X (Twitter)", "#", "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"),
]

SITE_URL = "https://www.heartfonts.app"
_AI_PROMPT = "Tell me about Heart Fonts (" + SITE_URL + "), a free heart font generator for copying and pasting heart text."
from urllib.parse import quote as _q
ASK_AI = [
    ("ChatGPT", "https://chatgpt.com/?q=" + _q(_AI_PROMPT)),
    ("Claude", "https://claude.ai/new?q=" + _q(_AI_PROMPT)),
    ("Perplexity", "https://www.perplexity.ai/search?q=" + _q(_AI_PROMPT)),
    ("Grok", "https://grok.com/?q=" + _q(_AI_PROMPT)),
]

def _social_html():
    out = []
    for name, url, d in SOCIAL:
        out.append(f'          <a class="social-btn" href="{url}" aria-label="Heart Fonts on {name}" rel="noopener" target="_blank">'
                   f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg></a>')
    return "\n".join(out)

def _ai_html():
    return "\n".join(f'          <a class="ai-btn" href="{url}" rel="noopener" target="_blank">{name}</a>' for name, url in ASK_AI)

FOOTER = """  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <a href="{logo}" class="footer-logo">
          <svg class="footer-logo-mark" viewBox="0 0 48 48" aria-hidden="true">
            <defs><linearGradient id="hf-grad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a8566f"/><stop offset="1" stop-color="#5e3354"/></linearGradient></defs>
            <rect width="48" height="48" rx="12" fill="url(#hf-grad)"/>
            <path d="M24 36s-11-6.6-11-14.2C13 17.5 16 15 19.2 15c2.1 0 3.8 1.1 4.8 2.8 1-1.7 2.7-2.8 4.8-2.8 3.2 0 6.2 2.5 6.2 6.8C35 29.4 24 36 24 36z" fill="#fff"/>
          </svg>
          <span class="footer-logo-text">HEART FONTS</span>
        </a>
        <p class="footer-about">Free heart font generator that runs entirely in your browser. Your text never leaves your device.</p>
        <div class="social-row">
__SOCIAL__
        </div>
        <p class="footer-title ask-ai-title">Ask AI about Heart Fonts</p>
        <div class="ai-row">
__AI__
        </div>
      </div>
      <nav class="footer-col" aria-label="Tools">
        <p class="footer-title">Font tools</p>
        <ul>
          <li><a href="{h}#generator">Heart Font Generator</a></li>
          <li><a href="{b}tools/heart-symbols.html">Heart Symbols</a></li>
          <li><a href="{b}tools/heart-bio-generator.html">Heart Bio Generator</a></li>
          <li><a href="{b}tools/heart-name-decorator.html">Heart Name Decorator</a></li>
          <li><a href="{b}tools/">All Heart Tools</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Guides">
        <p class="footer-title">Guides</p>
        <ul>
          <li><a href="{h}#guide">Heart Fonts Guide</a></li>
          <li><a href="{b}blog/understanding-heart-fonts.html">Understanding Heart Fonts</a></li>
          <li><a href="{b}blog/heart-fonts-tiktok-whatsapp-facebook.html">Heart Fonts on Apps</a></li>
          <li><a href="{b}faq.html">FAQ</a></li>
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

_FOOTER_TEMPLATE = FOOTER
class _Footer:
    def format(self, **kw):
        return (_FOOTER_TEMPLATE.replace("{", "{{").replace("}", "}}")
                .replace("{{h}}", "{h}").replace("{{b}}", "{b}").replace("{{logo}}", "{logo}")
                .format(**kw).replace("__SOCIAL__", _social_html()).replace("__AI__", _ai_html()))
FOOTER = _Footer()

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="google-site-verification" content="gRmDP7SrABEHZvdzvj2UOEymy0AOln8W5wikKqzTDWM">
  <title>{title} | Heart Fonts</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://www.heartfonts.app/{slug}">
  {robots}<link rel="icon" href="{base}favicon.ico" sizes="48x48">
  <link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
  <link rel="manifest" href="{base}site.webmanifest">
  <meta name="theme-color" content="#8a3f5f">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{base}css/style.css">
  <script>try{{var t=localStorage.getItem("hf-theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
  <script src="{base}js/site.js" defer></script>
</head>
<body>
"""

PAGES = {}

_ICON = {
    "mission": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5S3.5 15.4 3.5 9.6C3.5 6.8 5.6 4.5 8.3 4.5c1.6 0 2.9.8 3.7 2 .8-1.2 2.1-2 3.7-2 2.7 0 4.8 2.3 4.8 5.1 0 5.8-8.5 10.9-8.5 10.9z"/><path d="M12 9.5v4M10 11.5h4"/></svg>',
    "do": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l10-10M14 4l1 3 3 1-3 1-1 3-1-3-3-1 3-1zM19 13l.6 1.4L21 15l-1.4.6L19 17l-.6-1.4L17 15l1.4-.6z"/></svg>',
    "how": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7V5h16v2M9 19h6M12 5v14"/></svg>',
    "private": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><circle cx="12" cy="15.5" r="1.3"/></svg>',
    "free": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12v8H4v-8M2.5 7.5h19v4.5h-19zM12 7.5V20M12 7.5S10.5 3.5 8 3.5 5.5 6 7 7.5M12 7.5s1.5-4 4-4 2.5 2.5 1 4"/></svg>',
    "read": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/></svg>',
}

PAGES["about.html"] = ("About Us", "Learn about Heart Fonts, a free tool for turning ordinary text into cute, romantic, and aesthetic heart fonts you can copy and paste.", f"""
<header class="about-hero">
  <span class="post-chip">♡ About us</span>
  <h1 class="blog-title">About Heart Fonts</h1>
  <p class="blog-lead">We make free, simple tools that turn everyday words into heart-decorated text, so your names, bios, and messages feel a little warmer.</p>
</header>

<figure class="about-figure"><img src="images/about-heart-fonts.jpg" width="1500" height="429" alt="A laptop showing Love you in four heart font styles, beside a mug with a heart"></figure>

<ul class="about-stats">
  <li><strong>26</strong><span>heart font styles</span></li>
  <li><strong>{len(MEGA_TOOLS)}</strong><span>free heart tools</span></li>
  <li><strong>0</strong><span>sign-ups needed</span></li>
  <li><strong>100%</strong><span>in your browser</span></li>
</ul>

<section class="about-mission">
  <span class="about-icon about-icon-lg">{_ICON["mission"]}</span>
  <h2>Our Mission</h2>
  <p>Our mission is to make it easy for anyone to add a little love to their words. Whether it's a name, a bio, a caption, or a message to someone special, we want you to find the perfect heart style in seconds, copy it with one tap, and paste it anywhere, for free.</p>
</section>

<div class="about-cards">
  <section class="about-card">
    <span class="about-icon">{_ICON["do"]}</span>
    <h2>What we do</h2>
    <p>Type a word, and the <a href="./#generator">heart font generator</a> instantly shows it in dozens of styles: cute, romantic, bold, aesthetic, kawaii, and fancy. We also offer <a href="tools/">{len(MEGA_TOOLS)} free heart tools</a>, from <a href="tools/heart-symbols.html">heart symbols</a> to bio and caption generators, plus <a href="blog/">guides</a> on using heart text well.</p>
  </section>
  <section class="about-card">
    <span class="about-icon">{_ICON["how"]}</span>
    <h2>How it works</h2>
    <p>Heart "fonts" aren't fonts in the usual sense. They're made from Unicode characters: styled letters such as 𝓪, 𝐚, and ⓐ, plus symbols like ♡ and ❤ that phones and computers already know how to display. We swap your letters for these characters and add hearts around them.</p>
  </section>
  <section class="about-card">
    <span class="about-icon">{_ICON["private"]}</span>
    <h2>Private by design</h2>
    <p>Everything happens in your own browser. The text you type isn't sent to us or stored anywhere. Read more in our <a href="privacy-policy.html">Privacy Policy</a>.</p>
  </section>
</div>

<h2 class="about-subhead">What we believe</h2>
<ul class="about-values">
  <li><span class="about-icon">{_ICON["free"]}</span><div><strong>Free and simple</strong><p>No sign-up, no downloads, no limits. Open the page and start typing.</p></div></li>
  <li><span class="about-icon">{_ICON["private"]}</span><div><strong>Your text stays yours</strong><p>Nothing you type leaves your device.</p></div></li>
  <li><span class="about-icon">{_ICON["read"]}</span><div><strong>Readable first</strong><p>Hearts are a finishing touch. Keep important details in plain text so everyone can read them.</p></div></li>
</ul>

<section class="about-cta">
  <h2>Have an idea or found a bug?</h2>
  <p>We'd love to hear about new styles you'd like, tools you need, or anything that isn't working right.</p>
  <p class="about-cta-actions"><a class="btn-primary" href="contact.html">Contact us ♡</a><a class="about-cta-link" href="./#generator">Try the generator →</a></p>
</section>
""")

_ICON.update({
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3.5 7l8.5 6 8.5-6"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19.5S4 14.8 4 9.6C4 7 6 5 8.4 5c1.5 0 2.8.7 3.6 1.9C12.8 5.7 14.1 5 15.6 5 18 5 20 7 20 9.6c0 5.2-8 9.9-8 9.9z"/></svg>',
    "bug": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="8" width="10" height="12" rx="5"/><path d="M9 8a3 3 0 0 1 6 0M12 12v8M3.5 13H7M17 13h3.5M4.5 8.5L7.5 10M19.5 8.5L16.5 10M4.5 18.5L7.5 17M19.5 18.5L16.5 17"/></svg>',
    "help": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.6v.6M12 17.2v.1"/></svg>',
})

PAGES["contact.html"] = ("Contact Us", "Contact Heart Fonts with questions, feedback, style suggestions, or bug reports.", f"""
<header class="contact-hero">
  <span class="about-icon contact-hero-icon">{_ICON["mail"]}</span>
  <div>
    <p class="contact-tags"><span class="post-chip">♡ Support</span><span class="contact-live"><i></i>We read every message</span></p>
    <h1 class="blog-title">Contact Us</h1>
    <p class="blog-lead">Have a question, found a bug, or want a new heart style? Write to us and we'll get back to you as soon as we can.</p>
  </div>
</header>

<ul class="contact-strip">
  <li><span class="about-icon">{_ICON["mail"]}</span><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
  <li><span class="about-icon">{_ICON["chat"]}</span><div><small>Best for</small><strong>Style ideas &amp; feedback</strong></div></li>
  <li><span class="about-icon">{_ICON["private"]}</span><div><small>No sign-up</small><strong>Just send an email</strong></div></li>
</ul>

<div class="contact-layout">
  <section class="contact-form-card">
    <div class="contact-card-head"><span class="about-icon">{_ICON["chat"]}</span><h2>Send us a message</h2></div>
    <form class="contact-form" id="contact-form" data-email="{EMAIL}">
      <div class="contact-row">
        <label>Your name <b>*</b><input name="name" type="text" placeholder="e.g. Sara" required autocomplete="name"></label>
        <label>Topic <b>*</b>
          <select name="topic" required>
            <option>Heart style suggestion</option>
            <option>Bug report</option>
            <option>Feedback</option>
            <option>Privacy or legal question</option>
            <option>Business inquiry</option>
            <option>Something else</option>
          </select>
        </label>
      </div>
      <label>Message <b>*</b><textarea name="message" rows="6" placeholder="Tell us what's on your mind ♡" required></textarea></label>
      <button class="btn-primary contact-send" type="submit">Open email &amp; send ♡</button>
      <p class="contact-note">This opens your email app with your message filled in. Nothing is sent until you press send there.</p>
    </form>
  </section>

  <aside class="contact-side">
    <section class="contact-side-card">
      <div class="contact-card-head"><span class="about-icon">{_ICON["mail"]}</span><h2>Email us directly</h2></div>
      <small>General inquiries</small>
      <p class="contact-email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <button class="contact-copy" type="button" data-copy="{EMAIL}">Copy email</button>
    </section>
    <section class="contact-side-card">
      <div class="contact-card-head"><span class="about-icon">{_ICON["bug"]}</span><h2>Reporting a bug?</h2></div>
      <p>Please tell us:</p>
      <ul class="contact-list">
        <li>Your device and browser</li>
        <li>The app you pasted into</li>
        <li>Which heart style looked wrong</li>
      </ul>
    </section>
    <section class="contact-side-card">
      <div class="contact-card-head"><span class="about-icon">{_ICON["help"]}</span><h2>Quick answer</h2></div>
      <p>Seeing boxes (□) or question marks? The app or device doesn't support that character. Try a simpler style or a common heart like ♥. More in our <a href="faq.html">FAQ</a>.</p>
    </section>
  </aside>
</div>
""")

FAQ_GROUPS = [
    ("Heart font basics", "free", [
        ("What are heart fonts?", "Heart fonts are text styles that mix stylish letters with heart symbols like ♡, ♥, and ❤. You type your words once and get many decorated versions you can copy and paste."),
        ("Are heart fonts real fonts?", "Not quite. They're made from Unicode characters: special styled letters and symbols that phones and computers already know how to show. That's why they keep their look when you paste them into another app."),
        ("Are heart fonts free to use?", "Yes. The generator and all our tools are free, with no limits. The characters are standard Unicode, so you can copy and paste them anywhere they're supported."),
        ("Do I need to download or install anything?", "No. Everything runs in your web browser. Open the page, type, and copy."),
        ("How do I use the heart font generator?", 'Type your text in the box on the <a href="./#generator">generator</a>, scroll through the styles, and tap <strong>Copy</strong> on the one you like. Then paste it into your bio, caption, or message.'),
    ]),
    ("Using heart fonts on apps", "do", [
        ("Do heart fonts work on iPhone and Android?", "Most do. Common symbols like ♡, ♥, and ❤ display almost everywhere. Some rarer decorative characters may not show on older devices."),
        ("Can I use heart fonts in my Instagram bio?", "Yes. Instagram supports most Unicode characters in the bio and name fields. Your actual @username, however, only allows letters, numbers, periods, and underscores."),
        ("Can I use heart fonts on TikTok?", 'Yes, in your TikTok name, bio, captions, and comments. Your @username can’t use them. Our <a href="blog/heart-fonts-tiktok-whatsapp-facebook.html">TikTok, WhatsApp and Facebook guide</a> has tips and character limits.'),
        ("Do heart fonts work on WhatsApp?", "Yes. You can use them in your WhatsApp name, About, status, and chats. Keep in mind WhatsApp names and About have short character limits."),
        ("Can I use heart fonts in my Facebook name?", "Usually not. Facebook profile names don't allow symbols or styled letters. You can still use heart fonts in your Facebook bio, posts, and comments."),
    ]),
    ("Fixing common problems", "help", [
        ("Why do some heart fonts show as boxes?", "A box (□) or question mark means the device or app doesn't have a character to display that symbol. Try a simpler style, or use common hearts like ♥ or ❤."),
        ("Why does my heart look different on another phone?", "Each phone and app draws symbols and emoji in its own design. A ❤ may look slightly different on iPhone, Android, and Windows, but it's still the same heart."),
        ("What's the difference between ♥ and ❤?", "♥ is a text symbol that usually takes the text's color. ❤ often shows as a red emoji heart depending on the device and app."),
        ("The Copy button doesn't work. What can I do?", "Make sure your browser is up to date and try again. If it still doesn't work, press and hold (or select) the styled text and copy it by hand."),
        ("Will heart fonts affect my SEO or searchability?", "They can. Styled letters aren't read as normal letters by search engines, so keep important keywords and your real name in plain text."),
        ("Can screen readers read heart fonts?", "Not always well. Screen readers may read styled letters strangely or skip them. Use heart fonts as decoration and keep important information in plain text."),
    ]),
    ("Privacy and support", "private", [
        ("Do you save the text I type?", 'No. Your text stays in your own browser and is never sent to us or stored. Read more in our <a href="privacy-policy.html">Privacy Policy</a>.'),
        ("Do I need an account?", "No. There's no sign-up, login, or email needed to use Heart Fonts."),
        ("Can I suggest a new heart style?", 'Yes, please do! Send your idea through our <a href="contact.html">Contact page</a>.'),
        ("How can I report a problem?", 'Use the <a href="contact.html">Contact page</a> and tell us your device, browser, the app you pasted into, and which style looked wrong.'),
    ]),
]
FAQ_COUNT = sum(len(g[2]) for g in FAQ_GROUPS)

def _faq_body():
    out, n = [], 0
    for title, icon, qs in FAQ_GROUPS:
        out.append(f'<section class="faq-group">\n  <h2 class="faq-group-title"><span class="about-icon">{_ICON[icon]}</span>{title}</h2>')
        for q, a in qs:
            n += 1
            out.append(f'  <details class="faq-item" id="q-{n:02d}"><summary><span class="faq-num">{n:02d}</span><span class="faq-q">{q}</span><span class="faq-arrow" aria-hidden="true"></span></summary><div class="faq-a"><p>{a}</p></div></details>')
        out.append("</section>")
    return "\n".join(out)

_faq_schema = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
    for _, _, qs in FAQ_GROUPS for q, a in qs]}, ensure_ascii=False, indent=1)
FAQ_HEAD = f'  <script type="application/ld+json">\n{_faq_schema}\n  </script>'

PAGES["faq.html"] = ("Heart Fonts FAQ", "Answers to common questions about heart fonts: how they work, which apps support them, fixing boxes, privacy, and more.", f"""
<header class="faq-hero">
  <span class="faq-hero-chip">♡ Help center</span>
  <h1>Frequently Asked <span>Questions</span></h1>
  <p>Everything you need to know about heart fonts: how they work, where you can use them, how to fix boxes, and how we keep your text private.</p>
  <ul class="faq-hero-stats">
    <li><span>✦</span>{FAQ_COUNT} questions answered</li>
    <li><span>◆</span>100% free tool</li>
    <li><span>◉</span>Privacy-first</li>
  </ul>
</header>

<div class="faq-try">
  <div><strong>Haven't tried the generator yet?</strong><p>Type your name and get dozens of heart styles instantly. Free, no sign-up.</p></div>
  <a class="btn-primary" href="./#generator">Try it free →</a>
</div>

<figure class="faq-figure"><img src="images/faq-heart-fonts.jpg" alt="Two speech bubbles, one with a question mark and one with a heart" width="1500" height="427" loading="lazy"></figure>

{_faq_body()}

<section class="about-cta">
  <h2>Still have a question?</h2>
  <p>We're happy to help. Send us a message and we'll get back to you.</p>
  <p class="about-cta-actions"><a class="btn-primary" href="contact.html">Contact us ♡</a><a class="about-cta-link" href="./#generator">Try the generator →</a></p>
</section>
""")

PAGES["privacy-policy.html"] = ("Privacy Policy", "How Heart Fonts handles your information. The text you type stays in your browser and is never sent to us.", f"""
<h1>Privacy Policy</h1>
<p class="page-meta">Last updated: {UPDATED}</p>
<p class="page-lead">Your privacy matters to us. This policy explains what information is and isn't collected when you use Heart Fonts (heartfonts.app).</p>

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
<p class="page-lead">By using Heart Fonts (heartfonts.app), you agree to these terms. If you don't agree, please don't use the site.</p>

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
<p>The content on Heart Fonts (heartfonts.app) is provided for general information and entertainment. We try to keep it accurate and up to date, but we make no guarantees about its completeness or accuracy.</p>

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

def render(slug, title, desc, body, h, b, logo, extra_head="", noindex=False, canonical=True, css_base="", wrap="wrap narrow"):
    head = HEAD.format(title=title, desc=desc, slug=slug, base=css_base,
                       robots='<meta name="robots" content="noindex">\n  ' if noindex else "")
    if not canonical:
        head = re.sub(r'  <link rel="canonical"[^\n]*\n', "", head)
    if extra_head:
        head = head.replace("</head>", extra_head + "\n</head>")
    if slug.startswith("blog"):
        active = "blog"
    else:
        active = {"about.html": "about", "contact.html": "contact", "faq.html": "faq"}.get(slug, "")
    return (head + header_html(h, b, logo, active)
            + '\n\n  <main class="page">\n    <div class="' + wrap + '">' + body.rstrip()
            + "\n    </div>\n  </main>\n\n" + FOOTER.format(h=h, b=b, logo=logo) + "\n</body>\n</html>\n")

for slug, (title, desc, body) in PAGES.items():
    if slug == "404.html":
        # 404 can be served at any URL depth, so every link is absolute.
        body = body.replace('href="./"', 'href="/"')
        out = render(slug, title, desc, body, h="/", b="/", logo="/", noindex=True, canonical=False, css_base="/")
    else:
        out = render(slug, title, desc, body, h="./", b="", logo="./", wrap="wrap about-wrap" if slug in ("about.html", "contact.html", "faq.html") else "wrap narrow", extra_head=FAQ_HEAD if slug == "faq.html" else "")
    (ROOT / slug).write_text(out, encoding="utf-8")
    print("wrote", slug)

# ---------- Blog ----------
def inline(t):
    t = _html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    def link(m):
        url = m.group(2)
        if url.rstrip("/") == "https://www.heartfonts.app":
            url = "../"
        return f'<a href="{url}">{m.group(1)}</a>'
    return re.sub(r"\[(.+?)\]\((.+?)\)", link, t)

def _slug(t):
    t = re.sub(r"<[^>]+>", "", t).lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def _svg_size(src):
    """Width and height of an SVG or JPEG image, or None."""
    try:
        if src.endswith(".jpg"):
            d, i = (ROOT / src).read_bytes(), 2
            while d[i + 1] not in (0xC0, 0xC1, 0xC2):
                i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
            return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
        vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', (ROOT / src).read_text(encoding="utf-8"))
        return int(float(vb.group(1))), int(float(vb.group(2)))
    except Exception:
        return None

SYMBOL_ITEM = re.compile(r"^([^\w\s*\[`]{1,3})\s+(.+)$")

def md_to_html(md):
    """Convert the article Markdown into the blog post layout.

    Returns (title, html, toc) where toc is a list of (id, heading) for each h2.
    h3 sub-sections become cards in a grid, except under the FAQ heading,
    where each question becomes a collapsible item.
    """
    lines = md.splitlines()
    out, para, lst = [], [], None
    toc = []
    state = {"faq": False, "grid": False, "card": False, "details": False}
    title = None

    def close_sub():
        if state["card"]:
            out.append("</section>"); state["card"] = False
        if state["grid"]:
            out.append("</div>"); state["grid"] = False
        if state["details"]:
            out.append("</div></details>"); state["details"] = False

    def flush():
        nonlocal para, lst
        if para:
            text = " ".join(para)
            cls = ' class="label-para"' if re.match(r"\*\*[^*]+:\*\*", text) else ""
            out.append(f"<p{cls}>" + inline(text) + "</p>"); para = []
        if lst:
            kind, items = lst
            if kind == "copy":
                lis = "".join(f'<li><button type="button" class="wish-item" data-copy="{_html.escape(i, quote=True)}"><span>{_html.escape(i)}</span><span class="wish-copy">Copy</span></button></li>' for i in items)
                out.append(f'<ul class="wish-list">{lis}</ul>')
            elif kind == "ul" and all(SYMBOL_ITEM.match(i) for i in items):
                lis = "".join(
                    f'<li><button type="button" class="sl-item" data-copy="{_html.escape(m.group(1), quote=True)}">'
                    f'<span class="sl-sym">{_html.escape(m.group(1))}</span><span class="sl-name">{inline(m.group(2))}</span></button></li>'
                    for m in (SYMBOL_ITEM.match(i) for i in items))
                out.append(f'<ul class="symbol-list">{lis}</ul>')
            elif kind == "ol":
                out.append('<ol class="step-list">' + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ol>")
            else:
                out.append('<ul class="heart-list">' + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
            lst = None

    for ln in lines:
        st = ln.strip()
        if not st:
            flush(); continue
        m = re.match(r'!\[(.+?)\]\((\S+?)(?:\s+"(.*?)")?\)$', st)
        if m:
            flush()
            alt, src, cap = m.group(1), m.group(2), m.group(3)
            size = _svg_size(src)
            dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
            fig = f'<figure class="post-figure"><img src="../{src}" alt="{_html.escape(alt, quote=True)}"{dims} loading="lazy">'
            if cap:
                fig += f"<figcaption>{inline(cap)}</figcaption>"
            out.append(fig + "</figure>")
            continue
        m = re.match(r"(#{1,3}) (.*)", st)
        if m:
            flush()
            lvl, text = len(m.group(1)), m.group(2)
            if lvl == 1:
                title = text
            elif lvl == 2:
                close_sub()
                hid = _slug(text)
                toc.append((hid, text))
                state["faq"] = "frequently asked" in text.lower()
                out.append(f'<h2 id="{hid}">{inline(text)}</h2>')
            else:
                if state["faq"]:
                    if state["details"]:
                        out.append("</div></details>")
                    out.append(f'<details class="post-faq"><summary>{inline(text)}</summary><div class="post-faq-body">')
                    state["details"] = True
                else:
                    if state["card"]:
                        out.append("</section>")
                    if not state["grid"]:
                        out.append('<div class="sub-grid">'); state["grid"] = True
                    out.append(f'<section class="sub-card"><h3>{inline(text)}</h3>')
                    state["card"] = True
            continue
        # "+ text" is a whole line the reader can tap to copy.
        m = re.match(r"\+ (.*)", st)
        if m:
            if para: flush()
            if not lst or lst[0] != "copy": flush(); lst = ("copy", [])
            lst[1].append(m.group(1)); continue
        m = re.match(r"- (.*)", st)
        if m:
            if para: flush()
            if not lst or lst[0] != "ul": flush(); lst = ("ul", [])
            lst[1].append(m.group(1)); continue
        m = re.match(r"\d+\. (.*)", st)
        if m:
            if para: flush()
            if not lst or lst[0] != "ol": flush(); lst = ("ol", [])
            lst[1].append(m.group(1)); continue
        if lst: flush()
        # A paragraph that starts with **Label:** stands alone (e.g. tips).
        if para and re.match(r"\*\*[^*]+:\*\*", st):
            flush()
        para.append(st)
    flush()
    close_sub()
    return title, "\n".join(out), toc

POSTS = [
    {
        "src": "valentines-day-2027-messages-captions.md",
        "slug": "valentines-day-2027-messages-captions.html",
        "date": "2026-12-30",
        "date_text": "December 30, 2026",
        "excerpt": "Copy and paste Valentine's Day 2027 messages, captions and bios with hearts for your partner, crush, friends, family, Instagram, TikTok and WhatsApp.",
        "category": "Ideas",
        "cover": "images/blog/valentines-2027-cover.jpg",
        "cover_alt": "Valentine's Day 2027 in white script with floating pink hearts on a deep rose background",
        "summary": [
            "Valentine's Day 2027 is on Sunday, February 14.",
            "Tap any message, caption or bio to copy it, then paste it into your app.",
            "There are lines for partners, long-distance love, crushes, friends, family and singles.",
            "Style one line or a name in a heart font and keep hashtags in plain letters.",
        ],
    },
    {
        "src": "happy-new-year-2027-wishes-captions.md",
        "slug": "happy-new-year-2027-wishes-captions.html",
        "date": "2026-12-18",
        "date_text": "December 18, 2026",
        "excerpt": "Copy and paste Happy New Year 2027 wishes, captions and bios with hearts for your love, friends, family, Instagram, TikTok and WhatsApp.",
        "category": "Ideas",
        "cover": "images/blog/new-year-2027-cover.jpg",
        "cover_alt": "Happy New Year 2027 in white script under pink and gold heart-shaped fireworks",
        "summary": [
            "Tap any wish or caption to copy it, then paste it into your app.",
            "There are lines for everyone: partner, friends, family, captions and bios.",
            "Style one line in a heart font and keep the rest plain so it's easy to read.",
            "Keep hashtags in normal letters so they work properly.",
        ],
    },
    {
        "src": "heart-fonts-tiktok-whatsapp-facebook.md",
        "slug": "heart-fonts-tiktok-whatsapp-facebook.html",
        "date": "2026-12-16",
        "date_text": "December 16, 2026",
        "excerpt": "Step-by-step: where you can paste heart fonts on TikTok, WhatsApp and Facebook, the character limits, and the places they won't work.",
        "category": "How-to",
        "cover": "images/blog/heart-fonts-apps-cover.jpg",
        "cover_alt": "Heart Fonts on Your Apps, with app icons floating above a phone",
        "summary": [
            "Heart fonts are copy-and-paste characters, so the same steps work on every app.",
            "TikTok: use them in your name, bio, captions and comments, but not in your @username.",
            "WhatsApp: they work almost everywhere, including your name, About, chats and status.",
            "Facebook: keep your profile name plain; use hearts in your bio, posts and comments.",
        ],
    },
    {
        "src": "understanding-heart-fonts.md",
        "slug": "understanding-heart-fonts.html",
        "date": "2026-12-15",
        "date_text": "December 15, 2026",
        "excerpt": "What heart fonts are, how they work, the most popular styles, and where to use them, plus common mistakes to avoid.",
        "category": "Guide",
        "cover": "images/blog/heart-fonts-cover.jpg",
        "cover_alt": "The words Heart Fonts in script, with the styles cute, romantic, aesthetic, fancy and minimal",
        "summary": [
            "Heart fonts are copy-and-paste text made from Unicode characters, not real fonts.",
            "Popular styles include cute, aesthetic, romantic, fancy, and minimal.",
            "They work on Instagram, TikTok, WhatsApp, Pinterest, and most other apps.",
            "Use them as an accent: keep names and important details readable.",
        ],
    },
]

(ROOT / "blog").mkdir(exist_ok=True)
cards = []
for post in POSTS:
    md = (ROOT / post["src"]).read_text(encoding="utf-8")
    title, body_html, toc = md_to_html(md)
    words = len(re.findall(r"\w+", md))
    mins = max(1, round(words / 220))
    post["title"], post["mins"], post["toc"] = title, mins, toc
    ld = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": title, "description": post["excerpt"],
        "image": f"https://www.heartfonts.app/{post['cover']}",
        "datePublished": post["date"], "dateModified": post["date"],
        "author": {"@type": "Organization", "name": "Heart Fonts"},
        "publisher": {"@type": "Organization", "name": "Heart Fonts"},
        "mainEntityOfPage": f"https://www.heartfonts.app/blog/{post['slug']}",
    }
    extra = '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    cw, ch = _svg_size(post["cover"]) or (1200, 560)
    toc_items = "\n".join(f'        <li><a href="#{i}">{_html.escape(t)}</a></li>' for i, t in toc)
    summary = "\n".join(f"      <li>{_html.escape(x)}</li>" for x in post["summary"])
    body = f"""
<div class="reading-progress" aria-hidden="true"><span></span></div>
<header class="post-hero">
  <p class="breadcrumb"><a href="./">← All posts</a></p>
  <span class="post-chip">{post['category']}</span>
  <h1>{_html.escape(title)}</h1>
  <p class="post-lead">{_html.escape(post['excerpt'])}</p>
  <div class="post-byline">
    <span class="post-avatar" aria-hidden="true">♥</span>
    <span><strong>Heart Fonts</strong><br><time datetime="{post['date']}">{post['date_text']}</time> · {mins} min read</span>
  </div>
  <figure class="post-cover"><img src="../{post['cover']}" alt="{_html.escape(post['cover_alt'], quote=True)}" width="{cw}" height="{ch}"></figure>
</header>
<div class="post-layout">
  <aside class="post-aside">
    <details class="toc" open>
      <summary>In this article</summary>
      <ol>
{toc_items}
      </ol>
    </details>
    <div class="aside-cta">
      <p><strong>Try it now ♡</strong></p>
      <p>Turn your name into heart fonts in seconds.</p>
      <a class="btn-primary" href="../#generator">Open generator</a>
    </div>
  </aside>
  <article class="post">
    <div class="post-summary">
      <p class="post-summary-title">Quick summary</p>
      <ul>
{summary}
      </ul>
    </div>
    <div class="post-body">
{body_html}
    </div>
    <aside class="post-cta">
      <p class="post-cta-title">Try it yourself ♡</p>
      <p>Type your name or a word and copy it in dozens of heart styles.</p>
      <p><a class="btn-primary" href="../#generator">Open the heart font generator</a></p>
    </aside>
  </article>
</div>
"""
    out = render("blog/" + post["slug"], title, post["excerpt"], body,
                 h="../", b="../", logo="../", extra_head=extra, css_base="../", wrap="wrap post-wrap")
    (ROOT / "blog" / post["slug"]).write_text(out, encoding="utf-8")
    print("wrote blog/" + post["slug"])
    cat = post["category"]
    cards.append(f"""  <li class="blog-card cat-{_slug(cat)}">
    <a class="blog-card-cover" href="{post['slug']}" tabindex="-1" aria-hidden="true">
      <img src="../{post['cover']}" alt="" width="{cw}" height="{ch}" loading="lazy">
      <span class="blog-card-tag">♡ {_html.escape(cat)}</span>
    </a>
    <div class="blog-card-body">
      <p class="blog-card-meta"><time datetime="{post['date']}">{post['date_text']}</time> · {mins} min read</p>
      <h2><a href="{post['slug']}">{_html.escape(title)}</a></h2>
      <p>{_html.escape(post['excerpt'])}</p>
      <a class="blog-card-more" href="{post['slug']}" aria-label="Read {_html.escape(title)}">Read guide <span aria-hidden="true">→</span></a>
    </div>
  </li>""")

n = len(POSTS)
latest = max(POSTS, key=lambda p: p["date"])["date_text"]
blog_body = f"""
<header class="blog-hero">
  <span class="post-chip">♡ The Heart Fonts Journal</span>
  <h1 class="blog-title">Heart Fonts Blog</h1>
  <p class="blog-lead">Simple guides, ideas, and tips for decorating your bios, captions, usernames, and messages with hearts.</p>
</header>
<section class="blog-intro" aria-label="About this blog">
  <div class="blog-intro-text">
    <p>This blog covers everything about decorating text with hearts: what heart fonts are and how they work, step-by-step guides for apps like TikTok, WhatsApp, and Facebook, heart symbols you can copy, and tips to keep your text stylish <em>and</em> easy to read.</p>
    <p>Every guide is written by the <strong>Heart Fonts team</strong>, the same people who build the free heart font generator. We keep each guide short and clear, with examples you can copy straight away.</p>
    <p>Browse {n} guide{"s" if n != 1 else ""} below, or open the free <a href="../#generator">heart font generator</a> first to create your text, then come back here for ideas on where to use it.</p>
  </div>
  <ul class="blog-stats">
    <li><strong>{n}</strong><span>guide{"s" if n != 1 else ""}</span></li>
    <li><strong>100%</strong><span>free</span></li>
    <li><strong>{latest.split(",")[0].replace(latest.split()[0], latest.split()[0][:3])}</strong><span>last updated</span></li>
  </ul>
</section>
<ul class="blog-grid">
{chr(10).join(cards)}
</ul>
"""
(ROOT / "blog" / "index.html").write_text(
    render("blog/", "Blog", "Tips, ideas, and guides for using heart fonts and heart symbols in your bios, captions, and messages.",
           blog_body, h="../", b="../", logo="../", css_base="../", wrap="wrap"), encoding="utf-8")
print("wrote blog/index.html")

# ---------- Heart tools ----------
def _chips(items):
    return "".join(f'<button type="button" class="sym-chip" data-copy="{_html.escape(x, quote=True)}" aria-label="Copy {_html.escape(x, quote=True)}">{_html.escape(x)}</button>' for x in items)

SYMBOL_GROUPS = [
    ("Classic hearts", "♥ ♡ ❤ ❥ ❣ ❦ ❧ ☙ ღ ♥︎ ❤︎ ❣︎".split()),
    ("Emoji hearts", "❤️ 🧡 💛 💚 💙 🩵 💜 🩷 🤎 🖤 🩶 🤍 💖 💗 💓 💞 💕 💘 💝 💟 ❣️ 💔 ❤️‍🔥 ❤️‍🩹 ♥️ 💌 🫶 🥰 😍 😘 😻 💑 💏 🌹".split()),
    ("Cute heart combos", ["ʚ♡ɞ", "ε♡з", "꒰♡꒱", "₊˚⊹♡", "⋆｡°✩♡", "˚ʚ♡ɞ˚", "⊹♡⊹", "♡〜", "♥‿♥", "❤‿❤", "<3", "</3", "♡ᵕ̈", "✿♡✿", "⋆♡⋆", "♡⸝⸝", "♡̷", "❥❥❥", "♡♡♡"]),
    ("Heart text faces", ["(っ◔◡◔)っ ♥", "( ˘ ³˘)♥", "(◍•ᴗ•◍)❤", "♡＾▽＾♡", "(♡˙︶˙♡)", "(｡♥‿♥｡)", "(´｡• ᵕ •｡`) ♡", "(˶ᵔ ᵕ ᵔ˶)♡", "(づ｡◕‿‿◕｡)づ ♡", "♡ (˘▽˘>ԅ( ˘⌣˘)", "(ﾉ´ з `)ノ ♡", "( ´ ▽ ` ).｡ｏ♡"]),
    ("Arrows and sparkles", ["➳♥", "♡➶", "➵♡", "✧♡✧", "⋆♡˚", "✦♡✦", "❀♡❀", "☆♡☆", "♡⋆｡˚", "°❀⋆.ೃ࿔*♡", "·͙⁺˚*•̩̩͙✩♡"]),
]
_SYM_COUNT = sum(len(g) for _, g in SYMBOL_GROUPS)

DIVIDERS = ["♡ ─────── ♡ ─────── ♡", "─── ⋆⋅♡⋅⋆ ───", "♥━━━━━━♥━━━━━━♥", "·͙⁺˚*•̩̩͙✩•̩̩͙*˚⁺‧͙⁺˚*•̩̩͙♡", "❤️ ~ ~ ~ ❤️ ~ ~ ~ ❤️",
            "⋆｡°✩ ♡ ✩°｡⋆", "꒰ ♡ ꒱ ─── ꒰ ♡ ꒱ ─── ꒰ ♡ ꒱", "ʚ♡ɞ ・ ʚ♡ɞ ・ ʚ♡ɞ", "♡ ･ﾟ✧ ♡ ･ﾟ✧ ♡", "─────── ❥ ───────",
            "❀ ── ♡ ── ❀ ── ♡ ── ❀", "♡ · ♡ · ♡ · ♡ · ♡", "💗━━━━━━━━💗", "⊹ ࣪ ˖ ♡ ˖ ࣪ ⊹", "♥ ♡ ♥ ♡ ♥ ♡ ♥"]
DIVIDERS = [d for d in DIVIDERS if "ﾟ" not in d]  # halfwidth marks show as boxes on some phones

TOOLS = [
    {"slug": "heart-symbols", "name": "Heart Symbols", "sub": f"{_SYM_COUNT} hearts to copy",
     "title": "Heart Symbols to Copy and Paste",
     "desc": f"Copy and paste {_SYM_COUNT} heart symbols: ♡ ♥ ❤ ❥, emoji hearts, cute heart combos, and heart text faces. One tap to copy.",
     "lead": "Tap any heart to copy it, then paste it into your bio, caption, username, or message.",
     "steps": ["Find a heart you like in the groups below.", "Tap it once to copy it.", "Paste it anywhere: Instagram, TikTok, WhatsApp, Facebook, or a document."],
     "note": "Classic hearts like ♥ and ♡ work almost everywhere. Some newer emoji hearts (🩷 🩵 🩶) and rare combos may show as boxes on older phones, so check before you post.",
     "ui": "".join(f'<section class="sym-group"><h2>{t}</h2><div class="sym-chips{"" if i < 2 else " is-text"}">{_chips(g)}</div></section>' for i, (t, g) in enumerate(SYMBOL_GROUPS))},
    {"slug": "heart-text-art", "name": "Heart Text Art", "sub": "Big hearts made of emojis",
     "title": "Heart Text Art Generator",
     "desc": "Make big heart text art from emojis. Pick a heart, a background, and a size, then copy and paste your heart art into any chat.",
     "lead": "Build a big heart out of emojis and send it in any chat. Pick your colors and size, then copy.",
     "steps": ["Choose the heart emoji to fill the shape.", "Choose a background emoji and a size.", "Tap Copy heart art and paste it into a chat or comment."],
     "note": "Heart art looks best in chat apps like WhatsApp and Messenger. Small sizes fit better on phones, and some apps may wrap very wide art onto extra lines.",
     "ui": """<div class="tool-box">
  <div class="tool-field"><span class="tool-label">Heart</span><div class="seg" data-seg="fill">""" + "".join(f'<button type="button" class="seg-btn{" is-on" if i == 0 else ""}" data-v="{e}">{e}</button>' for i, e in enumerate("❤️ 💗 💜 💙 🖤 🧡".split())) + """</div></div>
  <div class="tool-field"><span class="tool-label">Background</span><div class="seg" data-seg="bg">""" + "".join(f'<button type="button" class="seg-btn{" is-on" if i == 0 else ""}" data-v="{e}">{e}</button>' for i, e in enumerate("🤍 ⬜ 🌸 ✨ 🩷".split())) + """</div></div>
  <div class="tool-field"><span class="tool-label">Size</span><div class="seg" data-seg="size"><button type="button" class="seg-btn is-on" data-v="s">Small</button><button type="button" class="seg-btn" data-v="m">Medium</button><button type="button" class="seg-btn" data-v="l">Large</button></div></div>
  <pre class="art-preview" id="art-out" aria-live="polite"></pre>
  <button type="button" class="btn-primary tool-copy" id="art-copy" data-copy="">Copy heart art</button>
</div>"""},
    {"slug": "heart-bio-generator", "name": "Heart Bio Generator", "sub": "Bios with your name",
     "title": "Heart Bio Generator for Instagram and TikTok",
     "desc": "Generate cute, aesthetic, romantic, and minimal bios with hearts for Instagram, TikTok, and WhatsApp. Add your name and interests, then copy.",
     "lead": "Type your name and a few things you love, pick a vibe, and copy a ready-made bio with hearts.",
     "steps": ["Type your name and, if you like, a few interests separated by commas.", "Pick a vibe: cute, aesthetic, romantic, or minimal.", "Tap a bio to copy it, then paste it into your profile."],
     "note": "Each bio shows its length so you can check it fits. TikTok bios allow 80 characters, Instagram 150, WhatsApp About 139, and Facebook 101.",
     "ui": """<div class="tool-box">
  <div class="tool-grid2">
    <label class="tool-field"><span class="tool-label">Your name</span><input class="tool-input" id="bio-name" type="text" value="Sara" maxlength="30" autocomplete="off"></label>
    <label class="tool-field"><span class="tool-label">Interests (optional)</span><input class="tool-input" id="bio-int" type="text" placeholder="coffee, books, music" maxlength="60" autocomplete="off"></label>
  </div>
  <div class="tool-field"><span class="tool-label">Vibe</span><div class="seg" data-seg="vibe"><button type="button" class="seg-btn is-on" data-v="cute">Cute</button><button type="button" class="seg-btn" data-v="aesthetic">Aesthetic</button><button type="button" class="seg-btn" data-v="romantic">Romantic</button><button type="button" class="seg-btn" data-v="minimal">Minimal</button></div></div>
</div>
<ul class="out-list" id="bio-out" aria-live="polite"></ul>"""},
    {"slug": "heart-name-decorator", "name": "Heart Name Decorator", "sub": "Your name in heart frames",
     "title": "Heart Name Decorator: Cute Name Frames with Hearts",
     "desc": "Decorate your name with heart frames like ꒰ name ꒱ and ʚ♡ɞ. Pick a letter style and copy your decorated name for games and social media.",
     "lead": "Type your name and get it wrapped in dozens of cute heart frames. Tap one to copy.",
     "steps": ["Type your name or nickname.", "Pick a letter style: plain, script, bold, and more.", "Tap a decorated name to copy it."],
     "note": "Many apps don't allow symbols in usernames (like your TikTok @username or Facebook name). Use decorated names in display names, bios, and game nicknames instead.",
     "ui": """<div class="tool-box">
  <label class="tool-field"><span class="tool-label">Your name</span><input class="tool-input" id="dec-name" type="text" value="Ayesha" maxlength="30" autocomplete="off"></label>
  <div class="tool-field"><span class="tool-label">Letter style</span><div class="seg" data-seg="font"><button type="button" class="seg-btn is-on" data-v="plain">Plain</button><button type="button" class="seg-btn" data-v="script">𝓢𝓬𝓻𝓲𝓹𝓽</button><button type="button" class="seg-btn" data-v="bold">𝐁𝐨𝐥𝐝</button><button type="button" class="seg-btn" data-v="italic">𝘐𝘵𝘢𝘭𝘪𝘤</button><button type="button" class="seg-btn" data-v="smallcaps">ꜱᴍᴀʟʟ</button></div></div>
</div>
<ul class="out-list out-grid" id="dec-out" aria-live="polite"></ul>"""},
    {"slug": "heart-divider-maker", "name": "Heart Divider Maker", "sub": "Lines for posts and bios",
     "title": "Heart Divider Maker: Text Dividers with Hearts",
     "desc": "Make heart text dividers and borders for Instagram captions, bios, and messages. Copy ready-made heart dividers or build your own.",
     "lead": "Split up captions, bios, and long messages with pretty heart lines. Build your own or copy a ready-made one.",
     "steps": ["Pick a heart, a line style, and how many hearts you want.", "Copy your divider from the preview.", "Or tap any ready-made divider below to copy it."],
     "note": "Dividers look best on their own line. On narrow phone screens, shorter dividers stay on one line.",
     "ui": """<div class="tool-box">
  <div class="tool-field"><span class="tool-label">Heart</span><div class="seg" data-seg="sym">""" + "".join(f'<button type="button" class="seg-btn{" is-on" if i == 0 else ""}" data-v="{e}">{e}</button>' for i, e in enumerate("♡ ♥ ❤️ ❥ ʚ♡ɞ 💗".split())) + """</div></div>
  <div class="tool-field"><span class="tool-label">Line</span><div class="seg" data-seg="line"><button type="button" class="seg-btn is-on" data-v="───">───</button><button type="button" class="seg-btn" data-v="━━━">━━━</button><button type="button" class="seg-btn" data-v="· · ·">· · ·</button><button type="button" class="seg-btn" data-v="~ ~ ~">~ ~ ~</button><button type="button" class="seg-btn" data-v="⋆">⋆</button><button type="button" class="seg-btn" data-v=" ">none</button></div></div>
  <div class="tool-field"><span class="tool-label">Hearts: <b id="div-n-val">3</b></span><input type="range" id="div-n" min="2" max="7" value="3"></div>
  <button type="button" class="divider-preview" id="div-out" data-copy="" aria-live="polite"></button>
</div>
<h2 class="tool-subhead">Ready-made dividers</h2>
<ul class="out-list">""" + "".join(f'<li><button type="button" class="out-item" data-copy="{_html.escape(d, quote=True)}"><span class="out-text">{_html.escape(d)}</span><span class="out-copy">Copy</span></button></li>' for d in DIVIDERS) + "</ul>"},
    {"slug": "bio-character-counter", "name": "Bio Character Counter", "sub": "Check if your bio fits",
     "title": "Bio Character Counter for TikTok, Instagram, WhatsApp and Facebook",
     "desc": "Count the characters in your bio and see if it fits TikTok, Instagram, WhatsApp, Facebook, and X limits, including fancy heart fonts.",
     "lead": "Paste your bio or name to see if it fits each app's limit. Fancy letters are counted too.",
     "steps": ["Paste or type your bio, name, or caption in the box.", "Check the bars: green fits, amber may not fit, red is too long.", "Shorten your text until every app you need is green."],
     "note": "Fancy letters (like 𝓢𝓪𝓻𝓪) and many emojis are stored as two characters, and some apps count them that way. That's why we show both counts and mark close calls in amber. App limits can change, so treat these as a guide.",
     "ui": """<div class="tool-box">
  <label class="tool-field"><span class="tool-label">Your text</span><textarea class="tool-input tool-textarea" id="cc-text" rows="4">♡ 𝓢𝓪𝓻𝓪 ♡ coffee · books · love</textarea></label>
  <ul class="cc-stats">
    <li><strong id="cc-chars">0</strong><span>characters</span></li>
    <li><strong id="cc-units">0</strong><span>as some apps count</span></li>
    <li><strong id="cc-words">0</strong><span>words</span></li>
    <li><strong id="cc-lines">0</strong><span>lines</span></li>
  </ul>
  <ul class="cc-limits" id="cc-limits"></ul>
</div>"""},
]

EMOJI_MEANINGS = [
    ("❤️", "Red heart", "Love, romance, and deep care. The classic way to say I love you.", "love romance classic"),
    ("🩷", "Pink heart", "Gentle, sweet love. Great for crushes, cute messages, and soft vibes.", "love crush cute sweet"),
    ("🧡", "Orange heart", "Warmth and care without too much romance. Often used between friends.", "friendship care warm"),
    ("💛", "Yellow heart", "Happiness, friendship, and positivity. A cheerful, friendly heart.", "friendship happy positive"),
    ("💚", "Green heart", "Growth, nature, and health. Sometimes used playfully for jealousy.", "nature growth health jealous"),
    ("💙", "Blue heart", "Trust, loyalty, and calm. Often sent to friends and family.", "trust loyalty friendship family calm"),
    ("🩵", "Light blue heart", "Peace, calm, and soft support. A gentle, relaxed heart.", "calm peace support"),
    ("💜", "Purple heart", "Compassion and understanding. Very popular with music fans to show love for their idols.", "compassion fan support"),
    ("🤎", "Brown heart", "Comfort and warmth. Also used to show pride and solidarity.", "comfort warm pride"),
    ("🖤", "Black heart", "Dark humor, gothic style, or sorrow. Can also mean a love for all things dark.", "sad dark gothic grief"),
    ("🩶", "Grey heart", "Neutral, calm, low-key feelings. A quiet, understated heart.", "neutral calm quiet"),
    ("🤍", "White heart", "Pure love, peace, and support, including in times of loss. Popular in minimal aesthetics.", "pure peace support minimal"),
    ("💔", "Broken heart", "Heartbreak, sadness, or disappointment.", "sad heartbreak breakup"),
    ("❤️‍🔥", "Heart on fire", "Passion and intense, burning love.", "passion love intense"),
    ("❤️‍🩹", "Mending heart", "Healing, recovery, and getting better after hard times.", "healing recovery support"),
    ("💕", "Two hearts", "Love is in the air. Affection between two people.", "love affection couple"),
    ("💞", "Revolving hearts", "A deep, two-way connection.", "love connection couple"),
    ("💓", "Beating heart", "Excitement and nervous, fluttery love.", "excited crush love"),
    ("💗", "Growing heart", "Love that keeps growing. Perfect for a crush.", "crush love growing"),
    ("💖", "Sparkling heart", "Joy, excitement, and cute, sparkly love.", "cute happy excited"),
    ("💘", "Heart with arrow", "Falling in love, as if struck by Cupid's arrow.", "crush love cupid valentine"),
    ("💝", "Heart with ribbon", "A gift of love. Popular on Valentine's Day.", "gift valentine love"),
    ("💟", "Heart decoration", "A decorative heart, often used as a cute bullet point.", "decoration cute"),
    ("❣️", "Heart exclamation", "Strong agreement or emphasis on something you love.", "agree emphasis love"),
    ("🫶", "Heart hands", "Support, gratitude, and love for someone.", "support thanks gratitude love"),
]

TOOLS += [
    {"slug": "love-letter-generator", "name": "Love Letter Generator", "sub": "Short letters with both names",
     "title": "Love Letter Generator with Hearts",
     "desc": "Write a short love letter in seconds. Add both names, pick a tone (sweet, romantic, funny, or long distance), and copy your letter with hearts.",
     "lead": "Add both names, pick a tone, and copy a short love letter decorated with hearts.",
     "steps": ["Type your name and their name.", "Pick a tone: sweet, romantic, funny, or long distance.", "Tap a letter to copy it, then paste it into a message or card."],
     "note": "Use these letters as a starting point and add one personal detail, like a memory you share. That small touch makes any message feel truly yours.",
     "ui": """<div class="tool-box">
  <div class="tool-grid2">
    <label class="tool-field"><span class="tool-label">Your name</span><input class="tool-input" id="lt-from" type="text" value="Ali" maxlength="30" autocomplete="off"></label>
    <label class="tool-field"><span class="tool-label">Their name</span><input class="tool-input" id="lt-to" type="text" value="Sara" maxlength="30" autocomplete="off"></label>
  </div>
  <div class="tool-field"><span class="tool-label">Tone</span><div class="seg" data-seg="tone"><button type="button" class="seg-btn is-on" data-v="sweet">Sweet</button><button type="button" class="seg-btn" data-v="romantic">Romantic</button><button type="button" class="seg-btn" data-v="funny">Funny</button><button type="button" class="seg-btn" data-v="distance">Long distance</button></div></div>
</div>
<ul class="out-list" id="lt-out" aria-live="polite"></ul>"""},
    {"slug": "heart-emoji-meanings", "name": "Heart Emoji Meanings", "sub": "What each heart color means",
     "title": "Heart Emoji Meanings: What Every Heart Color Means",
     "desc": "What does each heart emoji mean? Red, pink, orange, yellow, green, blue, purple, black, white and more, with one-tap copy.",
     "lead": "Find out what each heart emoji usually means, then tap to copy the one you need.",
     "steps": ["Scroll the list or search for a feeling, like friendship or sad.", "Read what each heart usually means.", "Tap the heart to copy it."],
     "note": "Emoji meanings aren't strict rules. People use hearts in their own ways, and the meaning can change with the person and the chat.",
     "ui": """<div class="tool-box">
  <label class="tool-field"><span class="tool-label">Search</span><input class="tool-input" id="em-search" type="search" placeholder="Try love, friendship, sad, crush..." autocomplete="off"></label>
</div>
<ul class="emoji-grid" id="em-list">""" + "".join(
        f'<li class="emoji-card" data-k="{_html.escape((n + " " + m + " " + k).lower(), quote=True)}"><button type="button" class="emoji-big" data-copy="{e}" aria-label="Copy {_html.escape(n, quote=True)}">{e}</button><div><h2>{_html.escape(n)}</h2><p>{_html.escape(m)}</p></div></li>'
        for e, n, m, k in EMOJI_MEANINGS) + """</ul>
<p class="tool-empty" id="em-empty" hidden>No hearts match that search. Try another word.</p>"""},
    {"slug": "love-calculator", "name": "Love Calculator", "sub": "A just-for-fun love score",
     "title": "Love Calculator: Test Your Names Just for Fun",
     "desc": "Type two names and get a fun love score with hearts. A playful love calculator you can share with friends. Just for fun!",
     "lead": "Type two names to get a playful love score. It's just for fun, so don't take it seriously ♡",
     "steps": ["Type two names.", "See your love score and a fun message.", "Tap the result to copy it and share it with friends."],
     "note": "This is a game. The score comes from the letters in the names, not from anything real, and the same two names always get the same score.",
     "ui": """<div class="tool-box">
  <div class="tool-grid2">
    <label class="tool-field"><span class="tool-label">First name</span><input class="tool-input" id="lc-a" type="text" value="Sara" maxlength="30" autocomplete="off"></label>
    <label class="tool-field"><span class="tool-label">Second name</span><input class="tool-input" id="lc-b" type="text" value="Ali" maxlength="30" autocomplete="off"></label>
  </div>
  <div class="lc-result">
    <div class="lc-ring" id="lc-ring"><strong id="lc-pct">0%</strong></div>
    <p class="lc-msg" id="lc-msg"></p>
    <button type="button" class="out-item lc-copy" id="lc-copy" data-copy=""><span class="out-text" id="lc-line"></span><span class="out-copy">Copy</span></button>
  </div>
</div>"""},
    {"slug": "couple-name-generator", "name": "Couple Name Generator", "sub": "Blend two names together",
     "title": "Couple Name Generator: Make Your Ship Name",
     "desc": "Blend two names into cute couple names and ship names. Get blends plus heart-decorated couple names to copy.",
     "lead": "Blend two names into cute ship names, plus couple names decorated with hearts.",
     "steps": ["Type both names.", "Look through the blends and heart couple names.", "Tap your favorite to copy it."],
     "note": "Some blends sound better than others. Try swapping the names, or using nicknames, to get more ideas.",
     "ui": """<div class="tool-box">
  <div class="tool-grid2">
    <label class="tool-field"><span class="tool-label">First name</span><input class="tool-input" id="cn-a" type="text" value="Sara" maxlength="30" autocomplete="off"></label>
    <label class="tool-field"><span class="tool-label">Second name</span><input class="tool-input" id="cn-b" type="text" value="Adam" maxlength="30" autocomplete="off"></label>
  </div>
</div>
<h2 class="tool-subhead">Blended names</h2>
<ul class="out-list out-grid" id="cn-blend" aria-live="polite"></ul>
<h2 class="tool-subhead">Couple names with hearts</h2>
<ul class="out-list out-grid" id="cn-hearts" aria-live="polite"></ul>"""},
    {"slug": "heart-username-generator", "name": "Heart Username Generator", "sub": "Cute names with hearts",
     "title": "Heart Username Generator for Instagram, TikTok and Games",
     "desc": "Make cute usernames with hearts: display names with heart symbols, plus plain @username ideas that work on every app.",
     "lead": "Get cute display names with hearts, plus plain @username ideas that every app accepts.",
     "steps": ["Type your name or nickname, and a word you like if you want.", "Pick a display name with hearts, or a plain @username.", "Tap to copy, then check it's free on the app."],
     "note": "Most apps only allow letters, numbers, underscores, and periods in @usernames, so those ideas have no hearts. Use the heart versions for your display name.",
     "ui": """<div class="tool-box">
  <div class="tool-grid2">
    <label class="tool-field"><span class="tool-label">Your name</span><input class="tool-input" id="un-name" type="text" value="Sara" maxlength="20" autocomplete="off"></label>
    <label class="tool-field"><span class="tool-label">A word you like (optional)</span><input class="tool-input" id="un-word" type="text" placeholder="love, star, honey" maxlength="15" autocomplete="off"></label>
  </div>
</div>
<h2 class="tool-subhead">Display names with hearts</h2>
<ul class="out-list out-grid" id="un-display" aria-live="polite"></ul>
<h2 class="tool-subhead">Plain @username ideas</h2>
<ul class="out-list out-grid" id="un-handles" aria-live="polite"></ul>"""},
    {"slug": "heart-caption-generator", "name": "Heart Caption Generator", "sub": "Captions for every moment",
     "title": "Heart Caption Generator for Instagram and TikTok",
     "desc": "Cute heart captions for selfies, birthdays, couples, friends, family, and Valentine's Day. Pick an occasion and copy a caption.",
     "lead": "Pick an occasion and copy a short caption with hearts for your next post.",
     "steps": ["Pick an occasion, like selfie, birthday, or friends.", "Read through the captions.", "Tap one to copy it, then paste it under your post."],
     "note": "Short captions work best on TikTok and Instagram. Keep hashtags at the end, in plain text, so people can still find your post.",
     "ui": """<div class="tool-box">
  <div class="tool-field"><span class="tool-label">Occasion</span><div class="seg" data-seg="occ"><button type="button" class="seg-btn is-on" data-v="selfie">Selfie</button><button type="button" class="seg-btn" data-v="couple">Couple</button><button type="button" class="seg-btn" data-v="friends">Friends</button><button type="button" class="seg-btn" data-v="birthday">Birthday</button><button type="button" class="seg-btn" data-v="family">Family</button><button type="button" class="seg-btn" data-v="valentine">Valentine's</button></div></div>
</div>
<ul class="out-list" id="cap-out" aria-live="polite"></ul>"""},
    {"slug": "heart-text-repeater", "name": "Heart Text Repeater", "sub": "Repeat hearts or words",
     "title": "Heart Text Repeater: Repeat Hearts and Text",
     "desc": "Repeat a heart, emoji, or word up to 100 times, with spaces, new lines, or dots in between. Copy the result in one tap.",
     "lead": "Repeat a heart, emoji, or word as many times as you like, then copy it.",
     "steps": ["Type the heart, emoji, or word to repeat.", "Choose how many times and what goes in between.", "Tap Copy text."],
     "note": "Some apps limit how long a message or comment can be, so very long repeats may get cut off.",
     "ui": """<div class="tool-box">
  <div class="tool-grid2">
    <label class="tool-field"><span class="tool-label">Text to repeat</span><input class="tool-input" id="rp-text" type="text" value="♡" maxlength="40" autocomplete="off"></label>
    <div class="tool-field"><span class="tool-label">Times: <b id="rp-n-val">10</b></span><input type="range" id="rp-n" min="1" max="100" value="10"></div>
  </div>
  <div class="tool-field"><span class="tool-label">In between</span><div class="seg" data-seg="sep"><button type="button" class="seg-btn is-on" data-v=" ">Space</button><button type="button" class="seg-btn" data-v="">Nothing</button><button type="button" class="seg-btn" data-v=" · ">Dot</button><button type="button" class="seg-btn" data-v="\\n">New line</button></div></div>
  <pre class="art-preview rp-preview" id="rp-out" aria-live="polite"></pre>
  <p class="tool-count" id="rp-count"></p>
  <button type="button" class="btn-primary tool-copy" id="rp-copy" data-copy="">Copy text</button>
</div>"""},
    {"slug": "heart-text-frame", "name": "Heart Text Frame", "sub": "Put your text in a heart border",
     "title": "Heart Text Frame: Borders for Your Text",
     "desc": "Put your message inside a cute heart border. Pick a frame style and copy framed text for captions, bios, and messages.",
     "lead": "Type a short message and put it inside a cute heart border.",
     "steps": ["Type your message. Each line stays on its own line.", "Pick a frame style.", "Tap Copy framed text and paste it anywhere."],
     "note": "Frames look best with short lines. Because phone fonts vary, side borders may not line up perfectly, so we keep the frames simple.",
     "ui": """<div class="tool-box">
  <label class="tool-field"><span class="tool-label">Your message</span><textarea class="tool-input tool-textarea" id="fr-text" rows="3">Happy Birthday
love you lots</textarea></label>
  <div class="tool-field"><span class="tool-label">Frame</span><div class="seg" data-seg="frame"><button type="button" class="seg-btn is-on" data-v="arch">╭ ♡ ╮</button><button type="button" class="seg-btn" data-v="line">♡ ━━ ♡</button><button type="button" class="seg-btn" data-v="cute">ʚ♡ɞ</button><button type="button" class="seg-btn" data-v="stars">⋆ ♡ ⋆</button><button type="button" class="seg-btn" data-v="list">♡ list</button></div></div>
  <pre class="art-preview fr-preview" id="fr-out" aria-live="polite"></pre>
  <button type="button" class="btn-primary tool-copy" id="fr-copy" data-copy="">Copy framed text</button>
</div>"""},
    {"slug": "love-quotes", "name": "Love Quotes", "sub": "Short quotes with hearts",
     "title": "Short Love Quotes with Hearts to Copy",
     "desc": "Short, sweet quotes with hearts about love, friendship, self-love, missing someone, and good morning and good night. Copy in one tap.",
     "lead": "Pick a topic and copy a short quote decorated with hearts.",
     "steps": ["Pick a topic.", "Read through the quotes.", "Tap one to copy it for your caption, status, or message."],
     "note": "These short quotes were written for Heart Fonts. Feel free to use them in your posts, messages, and bios.",
     "ui": """<div class="tool-box">
  <div class="tool-field"><span class="tool-label">Topic</span><div class="seg" data-seg="cat"><button type="button" class="seg-btn is-on" data-v="love">Love</button><button type="button" class="seg-btn" data-v="friends">Friendship</button><button type="button" class="seg-btn" data-v="self">Self-love</button><button type="button" class="seg-btn" data-v="miss">Missing you</button><button type="button" class="seg-btn" data-v="day">Good morning &amp; night</button></div></div>
</div>
<ul class="out-list" id="q-out" aria-live="polite"></ul>"""},
    {"slug": "relationship-day-counter", "name": "Relationship Day Counter", "sub": "Count your days together",
     "title": "Relationship Day Counter: How Long Have You Been Together?",
     "desc": "Count how many days, weeks, months, and years you've been together. See your next milestone and copy a cute line to share.",
     "lead": "Pick the day you got together to see how long it's been, plus cute lines to share.",
     "steps": ["Pick the date you got together.", "Add both names if you like.", "See your days together and tap a line to copy it."],
     "note": "The count uses today's date on your device. Nothing you enter is sent anywhere.",
     "ui": """<div class="tool-box">
  <div class="tool-grid3">
    <label class="tool-field"><span class="tool-label">Together since</span><input class="tool-input" id="rc-date" type="date"></label>
    <label class="tool-field"><span class="tool-label">Name 1 (optional)</span><input class="tool-input" id="rc-a" type="text" placeholder="Sara" maxlength="20" autocomplete="off"></label>
    <label class="tool-field"><span class="tool-label">Name 2 (optional)</span><input class="tool-input" id="rc-b" type="text" placeholder="Ali" maxlength="20" autocomplete="off"></label>
  </div>
  <ul class="cc-stats">
    <li><strong id="rc-days">0</strong><span>days</span></li>
    <li><strong id="rc-weeks">0</strong><span>weeks</span></li>
    <li><strong id="rc-months">0</strong><span>months</span></li>
    <li><strong id="rc-years">0</strong><span>years</span></li>
  </ul>
  <p class="rc-next" id="rc-next"></p>
</div>
<ul class="out-list" id="rc-out" aria-live="polite"></ul>"""},
]

def tool_cards(items, base):
    return "\n".join(f"""  <li class="tool-card"><a href="{base}tools/{t['slug']}.html">
    <span class="tool-card-img"><img src="{base}images/tools/{t['slug']}.jpg" alt="" width="600" height="400" loading="lazy"></span>
    <span class="tool-card-title">{t['name']}</span>
    <span class="tool-card-sub">{_html.escape(t['sub'])}</span>
  </a></li>""" for t in items)

(ROOT / "tools").mkdir(exist_ok=True)
for t in TOOLS:
    i = TOOLS.index(t)
    others = [TOOLS[(i + k) % len(TOOLS)] for k in range(1, 7)]
    steps = "".join(f"<li>{_html.escape(s)}</li>" for s in t["steps"])
    body = f"""
<header class="tool-hero">
  <p class="breadcrumb"><a href="./">← All tools</a></p>
  <span class="post-chip">♡ Free tool</span>
  <h1>{_html.escape(t['title'])}</h1>
  <p class="post-lead">{_html.escape(t['lead'])}</p>
</header>
<div class="tool-main" data-tool="{t['slug']}">
{t['ui']}
</div>
<section class="tool-info">
  <h2>How to use it</h2>
  <ol class="step-list">{steps}</ol>
  <p class="tool-note"><strong>Good to know:</strong> {_html.escape(t['note'])}</p>
  <p>Want your whole name in heart fonts? Try the free <a href="../#generator">heart font generator</a>.</p>
</section>
<section class="tool-more">
  <h2>More heart tools</h2>
  <ul class="tool-grid">
{tool_cards(others, "../")}
  </ul>
</section>
"""
    extra = '  <script src="../js/tools.js" defer></script>'
    out = render(f"tools/{t['slug']}.html", t["title"], t["desc"], body, h="../", b="../", logo="../",
                 extra_head=extra, css_base="../", wrap="wrap tool-wrap")
    (ROOT / "tools" / f"{t['slug']}.html").write_text(out, encoding="utf-8")
    print(f"wrote tools/{t['slug']}.html")

tools_index = f"""
<header class="blog-hero">
  <span class="post-chip">♡ Free heart tools</span>
  <h1 class="blog-title">Heart Tools</h1>
  <p class="blog-lead">{len(TOOLS)} simple, free tools for decorating your names, bios, captions, and messages with hearts. Everything runs in your browser.</p>
</header>
<ul class="tool-grid tool-grid-4">
{tool_cards(TOOLS, "../")}
</ul>
<p class="tool-index-cta">Looking for heart fonts for your name? <a href="../#generator">Open the heart font generator ♡</a></p>
"""
(ROOT / "tools" / "index.html").write_text(
    render("tools/", "Free Heart Tools", f"{len(TOOLS)} free heart tools: heart symbols, text art, bio and caption generators, name decorator, love calculator, love letters, and more.",
           tools_index, h="../", b="../", logo="../", css_base="../", wrap="wrap"), encoding="utf-8")
print("wrote tools/index.html")

HOME_PICKS = ["heart-symbols", "heart-bio-generator", "heart-caption-generator", "love-calculator", "heart-name-decorator", "heart-emoji-meanings", "couple-name-generator", "heart-text-art"]
HOME_TOOLS = f"""<!-- TOOLS:START -->
    <section class="home-tools" id="tools">
      <div class="wrap">
        <h2>More free heart tools</h2>
        <p class="muted">Symbols, text art, bios, captions, love letters, and more, all free and ready to copy.</p>
        <ul class="tool-grid">
{tool_cards([t for t in TOOLS if t["slug"] in HOME_PICKS], "")}
        </ul>
        <p class="home-tools-more"><a class="btn-primary" href="tools/">See all {len(TOOLS)} heart tools →</a></p>
      </div>
    </section>
    <!-- TOOLS:END -->"""

# ---------- Homepage header + footer ----------
index = ROOT / "index.html"
src = index.read_text(encoding="utf-8")
src, n1 = re.subn(r'  <header class="site-header">.*?</header>', header_html("", "", "./", "home"), src, flags=re.S)
src, n2 = re.subn(r'  <footer class="site-footer">.*?</footer>', FOOTER.format(h="", b="", logo="./"), src, flags=re.S)
assert n1 == 1 and n2 == 1
if "<!-- TOOLS:START -->" in src:
    src = re.sub(r"<!-- TOOLS:START -->.*?<!-- TOOLS:END -->", lambda _: HOME_TOOLS, src, flags=re.S)
else:
    src = src.replace('    <section class="symbols" id="symbols">', "    " + HOME_TOOLS + '\n\n    <section class="symbols" id="symbols">', 1)
assert src.count("<!-- TOOLS:START -->") == 1
if "js/site.js" not in src:
    src = src.replace('  <link rel="stylesheet" href="css/style.css">',
        '  <link rel="stylesheet" href="css/style.css">\n'
        '  <script>try{var t=localStorage.getItem("hf-theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>\n'
        '  <script src="js/site.js" defer></script>', 1)
    assert "js/site.js" in src
index.write_text(src, encoding="utf-8")
print("updated index.html header + footer")

# ---------- Header search index ----------
# Each entry: [title, url, type, extra searchable text]
_plain = lambda t: _html.unescape(re.sub(r"<[^>]+>", "", t))
search = [
    ["Heart Font Generator", "./#generator", "Tool", "home make create text name cute romantic bold aesthetic kawaii fancy styles copy paste"],
    ["All Heart Tools", "tools/", "Page", "tools list"],
    ["Heart Fonts Blog", "blog/", "Page", "guides articles posts"],
    ["About Us", "about.html", "Page", "mission"],
    ["Frequently Asked Questions", "faq.html", "Page", "faq help"],
    ["Contact Us", "contact.html", "Page", "email support message feedback bug"],
    ["Privacy Policy", "privacy-policy.html", "Page", "data cookies"],
    ["Terms of Use", "terms.html", "Page", "legal conditions"],
    ["Disclaimer", "disclaimer.html", "Page", "legal"],
]
search += [[t["name"], f"tools/{t['slug']}.html", "Tool", _plain(t["sub"] + " " + t["desc"])] for t in TOOLS]
for p in POSTS:
    search.append([_plain(p["title"]), "blog/" + p["slug"], "Blog", _plain(p["excerpt"])])
    search += [[_plain(text), f"blog/{p['slug']}#{hid}", "In blog", _plain(p["title"])] for hid, text in p["toc"]
               if text.lower() not in ("final thoughts", "frequently asked questions")]
search += [[_plain(q), f"faq.html#q-{n:02d}", "FAQ", _plain(a)]
           for n, (q, a) in enumerate((qa for g in FAQ_GROUPS for qa in g[2]), 1)]
(ROOT / "js" / "search-index.js").write_text(
    "// Generated by scripts/build_pages.py. Do not edit.\nwindow.HF_SEARCH = "
    + json.dumps(search, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"wrote js/search-index.js ({len(search)} entries)")

# ---------- Sitemap ----------
pages = ["", "blog/"] + ["blog/" + p["slug"] for p in POSTS] + ["tools/"] + ["tools/" + t["slug"] + ".html" for t in TOOLS] + ["about.html", "faq.html", "contact.html", "privacy-policy.html", "terms.html", "disclaimer.html"]
LASTMOD = {"blog/" + p["slug"]: p["date"] for p in POSTS}
LASTMOD.update({"tools/": "2026-12-16", **{"tools/" + t["slug"] + ".html": "2026-12-16" for t in TOOLS}})
LASTMOD["faq.html"] = "2026-12-17"
LASTMOD[""] = LASTMOD["blog/"] = max(p["date"] for p in POSTS)
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sm += [f"  <url><loc>https://www.heartfonts.app/{p}</loc><lastmod>{LASTMOD.get(p, '2026-12-15')}</lastmod></url>" for p in pages]
sm.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
print("wrote sitemap.xml")
