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
    themeBtn.setAttribute('aria-label', currentTheme() === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
  }

  if (themeBtn) {
    updateThemeLabel();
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
    if (e.key === 'Escape') { closeDropdown(); setMenu(false); }
  });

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
