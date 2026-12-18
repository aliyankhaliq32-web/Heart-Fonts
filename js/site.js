// Shared header behavior: mobile menu, Tools dropdown, and light/dark theme toggle.
(function () {
  'use strict';

  var root = document.documentElement;
  var header = document.querySelector('.site-header');
  if (!header) return;

  // ----- Theme toggle -----
  var themeBtn = header.querySelector('.theme-toggle');
  var darkQuery = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  function currentTheme() {
    var t = root.getAttribute('data-theme');
    if (t === 'light' || t === 'dark') return t;
    return darkQuery && darkQuery.matches ? 'dark' : 'light';
  }

  function updateThemeLabel() {
    if (!themeBtn) return;
    themeBtn.setAttribute('aria-checked', String(currentTheme() === 'dark'));
  }

  if (themeBtn) {
    updateThemeLabel();
    if (darkQuery && darkQuery.addEventListener) darkQuery.addEventListener('change', updateThemeLabel);
    themeBtn.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('hf-theme', next); } catch (e) { /* storage unavailable */ }
      updateThemeLabel();
    });
  }

  // ----- Mobile menu -----
  var menuBtn = header.querySelector('.menu-toggle');

  function setMenu(open) {
    header.classList.toggle('menu-open', open);
    if (menuBtn) {
      menuBtn.setAttribute('aria-expanded', String(open));
      menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    }
  }

  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      setSearch(false);
      setMenu(!header.classList.contains('menu-open'));
    });
  }

  // Close the menu after choosing a link (important for same-page #links).
  Array.prototype.forEach.call(header.querySelectorAll('.site-menu a'), function (a) {
    a.addEventListener('click', function () { setMenu(false); closeDropdown(); });
  });

  // ----- Tools dropdown -----
  var dropdown = header.querySelector('.dropdown');
  var ddBtn = dropdown && dropdown.querySelector('.dropdown-toggle');

  function closeDropdown() {
    if (!dropdown) return;
    dropdown.classList.remove('is-open');
    if (ddBtn) ddBtn.setAttribute('aria-expanded', 'false');
  }

  if (ddBtn) {
    ddBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = dropdown.classList.toggle('is-open');
      ddBtn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('click', function (e) {
      if (!dropdown.contains(e.target)) closeDropdown();
    });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closeDropdown(); setMenu(false); setSearch(false); }
  });

  // ----- Search -----
  var search = header.querySelector('.site-search');
  var searchBtn = header.querySelector('.search-toggle');
  var searchInput = search && search.querySelector('input');
  var panel = search && search.querySelector('.search-panel');
  var searchBase = search ? search.getAttribute('data-base') : '';
  var indexState = '';
  var picked = -1;
  var SKIP = /^(a|an|and|are|can|do|does|for|how|i|in|is|my|of|on|the|to|what|with)$/;

  function setSearch(open) {
    if (!search) return;
    header.classList.toggle('search-open', open);
    if (searchBtn) {
      searchBtn.setAttribute('aria-expanded', String(open));
      searchBtn.setAttribute('aria-label', open ? 'Close search' : 'Open search');
    }
    if (!open) panel.hidden = true;
  }

  // The index is only downloaded when someone starts using the search.
  function loadIndex() {
    if (indexState) return;
    indexState = 'loading';
    var s = document.createElement('script');
    s.src = searchBase + 'js/search-index.js';
    s.onload = function () { indexState = 'ready'; showResults(); };
    s.onerror = function () { indexState = 'failed'; showResults(); s.remove(); indexState = ''; };
    document.head.appendChild(s);
  }

  function words(t) { return t.toLowerCase().replace(/['’]/g, '').split(/[^\p{L}\p{N}]+/u).filter(Boolean); }

  function find(q) {
    var all = words(q);
    if (!all.length) all = ['heart', 'symbols']; // someone typed ♡ or an emoji
    var terms = all.filter(function (w) { return !SKIP.test(w); });
    if (!terms.length) terms = all;
    var weight = { Tool: 3, Blog: 2, Page: 2, FAQ: 1 };
    return window.HF_SEARCH.map(function (e, n) {
      var title = words(e[0]), extra = words(e[3]), score = 0;
      for (var i = 0; i < terms.length; i++) {
        var w = terms[i];
        var starts = function (x) { return x.indexOf(w) === 0; };
        if (title.indexOf(w) > -1) score += 12;
        else if (title.some(starts)) score += 9;
        else if (extra.some(starts)) score += 3;
        else return null;
      }
      return { e: e, n: n, score: score + (weight[e[2]] || 0) };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score || a.n - b.n; }).slice(0, 7)
      .map(function (r) { return r.e; });
  }

  function note(text) {
    var p = document.createElement('p');
    p.className = 'search-note';
    p.setAttribute('role', 'status');
    p.textContent = text;
    panel.appendChild(p);
  }

  function resultLink(e) {
    var a = document.createElement('a');
    a.className = 'search-result';
    a.href = searchBase + e[1];
    var title = document.createElement('span');
    title.className = 'search-title';
    title.textContent = e[0];
    var type = document.createElement('span');
    type.className = 'search-type';
    type.textContent = e[2];
    a.appendChild(title); a.appendChild(type);
    a.addEventListener('click', function () { setSearch(false); });
    panel.appendChild(a);
  }

  function showResults() {
    var q = searchInput.value.trim();
    panel.textContent = '';
    picked = -1;
    panel.hidden = !q;
    if (!q) return;
    if (indexState === 'failed') { note('Search could not load. Please try again.'); return; }
    if (indexState !== 'ready') { note('Searching…'); return; }
    var found = find(q);
    if (!found.length) {
      note('Nothing found for “' + q + '”. These may help:');
      found = window.HF_SEARCH.slice(0, 2);
    }
    found.forEach(resultLink);
  }

  function pick(step) {
    var links = panel.querySelectorAll('.search-result');
    if (panel.hidden || !links.length) return;
    if (picked > -1) links[picked].classList.remove('is-picked');
    picked = (picked + step + links.length) % links.length;
    if (picked < 0) picked = 0;
    links[picked].classList.add('is-picked');
    links[picked].scrollIntoView({ block: 'nearest' });
  }

  if (search) {
    searchInput.addEventListener('focus', function () { loadIndex(); showResults(); });
    searchInput.addEventListener('input', function () { loadIndex(); showResults(); });
    searchInput.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); pick(1); }
      if (e.key === 'ArrowUp') { e.preventDefault(); pick(picked < 0 ? 0 : -1); }
    });
    search.addEventListener('submit', function (e) {
      e.preventDefault();
      var links = panel.querySelectorAll('.search-result');
      // With no match, Enter keeps the suggestions open instead of jumping to one.
      if (picked < 0 && panel.querySelector('.search-note')) return;
      if (links.length) links[Math.max(picked, 0)].click();
    });
    document.addEventListener('click', function (e) {
      if (!search.contains(e.target) && !(searchBtn && searchBtn.contains(e.target))) setSearch(false);
    });
    search.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !search.contains(e.relatedTarget)) panel.hidden = true;
    });
    if (searchBtn) searchBtn.addEventListener('click', function () {
      var open = !header.classList.contains('search-open');
      setMenu(false);
      setSearch(open);
      if (open) searchInput.focus();
    });
  }

  // ----- Header lifts into a floating card once the page is scrolled -----
  var floatHeader = function () { header.classList.toggle('is-floating', window.pageYOffset > 24); };
  window.addEventListener('scroll', floatHeader, { passive: true });
  floatHeader();

  // ----- Back to top button: shows after scrolling down one screen -----
  var topBtn = document.createElement('button');
  topBtn.type = 'button';
  topBtn.className = 'to-top';
  topBtn.setAttribute('aria-label', 'Back to top');
  topBtn.title = 'Back to top';
  topBtn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5.5 11.5L12 5l6.5 6.5"/></svg>';
  document.body.appendChild(topBtn);
  var toggleTop = function () { topBtn.classList.toggle('is-visible', window.pageYOffset > window.innerHeight * 0.8); };
  window.addEventListener('scroll', toggleTop, { passive: true });
  toggleTop();
  topBtn.addEventListener('click', function () {
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: calm ? 'instant' : 'smooth' });
    topBtn.blur();
  });

  // ----- FAQ: open the question a link points to -----
  function openFromHash() {
    var el = /^#q-\d+$/.test(location.hash) && document.getElementById(location.hash.slice(1));
    if (el) { el.open = true; el.scrollIntoView(); }
  }
  window.addEventListener('hashchange', openFromHash);
  openFromHash();

  // ----- Blog post: reading progress, contents highlight, copy buttons -----
  var post = document.querySelector('.post-body');
  if (post) {
    var bar = document.querySelector('.reading-progress span');
    var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
    var heads = tocLinks.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    var toc = document.querySelector('.toc');
    if (toc && window.matchMedia && window.matchMedia('(max-width: 960px)').matches) toc.removeAttribute('open');

    var onScroll = function () {
      var r = post.getBoundingClientRect();
      var total = r.height - window.innerHeight;
      var pct = total > 0 ? Math.min(1, Math.max(0, -r.top / total)) : 1;
      if (bar) bar.style.width = (pct * 100) + '%';
      var current = -1;
      heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top < 140) current = i; });
      tocLinks.forEach(function (a, i) { a.classList.toggle('is-current', i === current); });
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // Copy buttons outside the generator page (the generator handles its own).
  if (!document.getElementById('text-input')) {
    var toastEl;
    var toast = function (msg) {
      if (!toastEl) {
        toastEl = document.createElement('div');
        toastEl.className = 'toast';
        toastEl.setAttribute('role', 'status');
        document.body.appendChild(toastEl);
      }
      toastEl.textContent = msg;
      toastEl.classList.add('is-visible');
      clearTimeout(toastEl._t);
      toastEl._t = setTimeout(function () { toastEl.classList.remove('is-visible'); }, 1600);
    };
    document.addEventListener('click', function (e) {
      var el = e.target.closest ? e.target.closest('[data-copy]') : null;
      if (!el) return;
      var value = el.getAttribute('data-copy');
      var done = function () {
        el.classList.add('is-copied');
        toast(value.length > 32 || value.indexOf('\n') > -1 ? 'Copied ♡' : 'Copied ' + value);
        setTimeout(function () { el.classList.remove('is-copied'); }, 1400);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(value).then(done, function () { toast('Could not copy. Select it and copy instead.'); });
      } else {
        var ta = document.createElement('textarea');
        ta.value = value; ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        try { document.execCommand('copy'); done(); } catch (err) { toast('Could not copy. Select it and copy instead.'); }
        document.body.removeChild(ta);
      }
    });
  }
})();

// Contact form: open the visitor's email app with the message filled in.
(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    var subject = f.topic.value + " from " + f.name.value.trim();
    var body = f.message.value.trim() + "\n\n- " + f.name.value.trim();
    window.location.href = "mailto:" + form.getAttribute("data-email") +
      "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  });
})();

// Opening the site straight from a folder on your computer (file://) has no server to
// turn "blog/" into "blog/index.html", so do it here. Does nothing on the live site.
if (location.protocol === "file:") {
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (a && a.protocol === "file:" && a.pathname.slice(-1) === "/") a.pathname += "index.html";
  }, true);
}
