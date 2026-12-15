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
})();
