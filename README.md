# Heart Fonts ♡

A free heart font generator. Type a name or a word, and the site turns it into dozens of cute, romantic, and aesthetic heart styles that you can copy and paste into Instagram, TikTok, WhatsApp, Discord, and more.

**Live site:** https://www.heartfonts.app

## Features

- **Heart font generator:** 26 styles built from Unicode letters and heart symbols, with filters for Cute, Romantic, Bold, Aesthetic, Kawaii, and Fancy.
- **One-click copy:** copy any style, or any of 32 heart symbols (♡ ♥ ❤ 💕 🩷 🫶 …).
- **Guide and FAQ:** a full article on heart fonts, with answers to common questions.
- **Blog:** articles about heart fonts and how to use them.
- **Info pages:** About Us, Contact Us, Privacy Policy, Terms of Use, and Disclaimer.
- **Private:** everything runs in the browser, so the text people type is never sent anywhere.
- **Works everywhere:** works on phones and computers, and switches to dark colors in dark mode.
- **Search-friendly:** includes page descriptions, FAQ and blog details for Google, `sitemap.xml`, and `robots.txt`.

## Project structure

```
index.html               Homepage: generator, heart symbols, guide, FAQ
css/style.css            All styles (light and dark mode)
js/generator.js          The heart font generator and copy buttons
blog/                    Blog list page and blog posts
about.html               About Us
contact.html             Contact Us
privacy-policy.html      Privacy Policy
terms.html               Terms of Use
disclaimer.html          Disclaimer
404.html                 "Page not found" page
sitemap.xml, robots.txt  Help search engines find the pages
scripts/build_pages.py   Builds the info pages, blog, footer and sitemap
understanding-heart-fonts.md   Source text of the first blog post
```

It's a plain HTML, CSS, and JavaScript site. There are no frameworks and nothing to install.

## Preview locally

Open `index.html` in your browser. To preview it the way it works online, including the `/blog/` links, run a small local server from the project folder:

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Adding a blog post

1. Save the article as a Markdown file (`.md`) in the project folder.
2. In `scripts/build_pages.py`, add an entry for it to the `POSTS` list, with its file name, page name, date, and a one-sentence summary.
3. Run `python3 scripts/build_pages.py`.

The script creates the post page, adds it to the blog list, and updates `sitemap.xml`.

## Changing the header, footer, or info pages

The header, footer, info pages, and blog are all built by `scripts/build_pages.py`, so make changes there and run the script again. If you edit those HTML files directly, your changes will be overwritten the next time the script runs.

## Deployment

The site is hosted on Vercel at https://www.heartfonts.app (the domain `heartfonts.app` redirects there) and updates automatically every time changes are pushed to the `main` branch on GitHub.
# y999
