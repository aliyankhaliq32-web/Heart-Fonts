(function () {
  'use strict';

  // Build a converter that maps A–Z, a–z and 0–9 onto a Unicode letter block.
  // `ex` holds letters that live outside the block (Unicode "holes").
  function makeAlpha(opts) {
    var U = opts.U, L = opts.L, D = opts.D, ex = opts.ex || {};
    return function (s) {
      return Array.from(s).map(function (ch) {
        if (ex[ch]) return ex[ch];
        var c = ch.codePointAt(0);
        if (U != null && c >= 65 && c <= 90) return String.fromCodePoint(U + c - 65);
        if (L != null && c >= 97 && c <= 122) return String.fromCodePoint(L + c - 97);
        if (D != null && c >= 48 && c <= 57) return String.fromCodePoint(D + c - 48);
        return ch;
      }).join('');
    };
  }

  var circledDigits = { '0': '⓪' };
  for (var i = 1; i <= 9; i++) circledDigits[String(i)] = String.fromCodePoint(0x2460 + i - 1);

  var smallCapsMap = Array.from('ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ');

  var f = {
    plain: function (s) { return s; },
    bold: makeAlpha({ U: 0x1D400, L: 0x1D41A, D: 0x1D7CE }),
    italic: makeAlpha({ U: 0x1D434, L: 0x1D44E, ex: { h: 'ℎ' } }),
    boldItalic: makeAlpha({ U: 0x1D468, L: 0x1D482 }),
    script: makeAlpha({
      U: 0x1D49C, L: 0x1D4B6,
      ex: { B: 'ℬ', E: 'ℰ', F: 'ℱ', H: 'ℋ', I: 'ℐ', L: 'ℒ', M: 'ℳ', R: 'ℛ', e: 'ℯ', g: 'ℊ', o: 'ℴ' }
    }),
    boldScript: makeAlpha({ U: 0x1D4D0, L: 0x1D4EA }),
    fraktur: makeAlpha({ U: 0x1D504, L: 0x1D51E, ex: { C: 'ℭ', H: 'ℌ', I: 'ℑ', R: 'ℜ', Z: 'ℨ' } }),
    boldFraktur: makeAlpha({ U: 0x1D56C, L: 0x1D586 }),
    doubleStruck: makeAlpha({
      U: 0x1D538, L: 0x1D552, D: 0x1D7D8,
      ex: { C: 'ℂ', H: 'ℍ', N: 'ℕ', P: 'ℙ', Q: 'ℚ', R: 'ℝ', Z: 'ℤ' }
    }),
    sans: makeAlpha({ U: 0x1D5A0, L: 0x1D5BA, D: 0x1D7E2 }),
    sansBold: makeAlpha({ U: 0x1D5D4, L: 0x1D5EE, D: 0x1D7EC }),
    sansItalic: makeAlpha({ U: 0x1D608, L: 0x1D622 }),
    sansBoldItalic: makeAlpha({ U: 0x1D63C, L: 0x1D656 }),
    mono: makeAlpha({ U: 0x1D670, L: 0x1D68A, D: 0x1D7F6 }),
    bubble: makeAlpha({ U: 0x24B6, L: 0x24D0, ex: circledDigits }),
    fullwidth: makeAlpha({ U: 0xFF21, L: 0xFF41, D: 0xFF10, ex: { ' ': '　' } }),
    smallCaps: function (s) {
      return Array.from(s.toLowerCase()).map(function (ch) {
        var c = ch.charCodeAt(0);
        return c >= 97 && c <= 122 ? smallCapsMap[c - 97] : ch;
      }).join('');
    }
  };

  function wrap(left, right, font) {
    return function (s) { return left + ' ' + font(s) + ' ' + right; };
  }

  // Put a heart between every letter, and a spaced heart between words.
  function between(sym, font) {
    return function (s) {
      return s.split(/\s+/).filter(Boolean).map(function (w) {
        return Array.from(font(w)).join(sym);
      }).join(' ' + sym + ' ');
    };
  }

  // Put a heart after every letter.
  function after(sym, font) {
    return function (s) {
      return s.split(/\s+/).filter(Boolean).map(function (w) {
        return Array.from(font(w)).map(function (c) { return c + sym; }).join('');
      }).join(' ');
    };
  }

  function lower(font) { return function (s) { return font(s.toLowerCase()); }; }
  function upper(font) { return function (s) { return font(s.toUpperCase()); }; }

  var styles = [
    { name: 'Sweet script', tags: 'cute romantic', fn: wrap('♡', '♡', f.boldScript) },
    { name: 'Bold love', tags: 'bold romantic', fn: wrap('❤', '❤', f.bold) },
    { name: 'Romantic script', tags: 'romantic', fn: wrap('💕', '💕', f.boldScript) },
    { name: 'Hearts between letters', tags: 'cute bold', fn: between('♥', upper(f.plain)) },
    { name: 'Kawaii frame', tags: 'kawaii cute', fn: wrap('꒰ა ♡', '♡ ໒꒱', f.script) },
    { name: 'Bubble hearts', tags: 'cute kawaii', fn: wrap('♡', '♡', lower(f.bubble)) },
    { name: 'Soft girl', tags: 'aesthetic cute', fn: wrap('꒰ ♡', '♡ ꒱', lower(f.sansItalic)) },
    { name: 'Sparkle hearts', tags: 'aesthetic kawaii', fn: wrap('⋆｡˚ ♡', '♡ ˚｡⋆', f.script) },
    { name: 'Heart wings', tags: 'cute kawaii', fn: wrap('ʚ♡ɞ', 'ʚ♡ɞ', f.boldScript) },
    { name: 'Small caps', tags: 'aesthetic', fn: wrap('♡', '♡', f.smallCaps) },
    { name: 'Gothic love', tags: 'fancy', fn: wrap('♥', '♥', f.fraktur) },
    { name: 'Bold gothic', tags: 'fancy bold', fn: wrap('❣', '❣', f.boldFraktur) },
    { name: 'Heart after letters', tags: 'cute', fn: after('♡', lower(f.plain)) },
    { name: 'Sparkling bold', tags: 'bold', fn: wrap('💖', '💖', f.sansBold) },
    { name: 'Cupid arrow', tags: 'romantic fancy', fn: wrap('💘', '💘', f.boldItalic) },
    { name: 'Outline', tags: 'fancy aesthetic', fn: wrap('❥', '❥', f.doubleStruck) },
    { name: 'Heart eyes', tags: 'kawaii', fn: function (s) { return '(｡♥‿♥｡) ' + f.sansItalic(s); } },
    { name: 'Heart divider', tags: 'aesthetic', fn: wrap('♡━━', '━━♡', f.sans) },
    { name: 'Ribbon', tags: 'cute aesthetic', fn: wrap('🎀', '🎀', f.smallCaps) },
    { name: 'Georgian heart', tags: 'fancy', fn: wrap('ღ', 'ღ', f.italic) },
    { name: 'Typewriter', tags: 'aesthetic', fn: wrap('💗', '💗', lower(f.mono)) },
    { name: 'Wide hearts', tags: 'aesthetic', fn: wrap('💞', '💞', f.fullwidth) },
    { name: 'Heart rain', tags: 'cute', fn: wrap('♡ ♥ ♡', '♡ ♥ ♡', f.sansBoldItalic) },
    { name: 'Bubble chain', tags: 'cute kawaii', fn: between('♡', lower(f.bubble)) },
    { name: 'White heart', tags: 'aesthetic', fn: wrap('🤍', '🤍', lower(f.sans)) },
    { name: 'Heart arrow', tags: 'romantic', fn: function (s) { return '➳♥ ' + f.script(s) + ' ♥'; } }
  ];

  var symbols = ['♡', '♥', '❤', '❣', '❥', 'ღ', '❦', '❧', '💕', '💖', '💗', '💘', '💞', '💓', '💝', '💟',
    '❤️', '🩷', '🧡', '💛', '💚', '💙', '🩵', '💜', '🤎', '🖤', '🩶', '🤍', '💔', '❤️‍🔥', '❤️‍🩹', '🫶'];

  var input = document.getElementById('text-input');
  var clearBtn = document.getElementById('clear-btn');
  var results = document.getElementById('results');
  var grid = document.getElementById('symbol-grid');
  var toast = document.getElementById('toast');
  var filter = 'all';
  var toastTimer;

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy') ? resolve() : reject(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }

  function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add('is-visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('is-visible'); }, 1600);
  }

  function render() {
    var text = input.value.trim() || 'Love you';
    results.innerHTML = '';
    styles.forEach(function (st) {
      if (filter !== 'all' && st.tags.split(' ').indexOf(filter) === -1) return;
      var out = st.fn(text);

      var li = document.createElement('li');
      li.className = 'result';

      var body = document.createElement('div');
      body.className = 'result-body';
      var name = document.createElement('div');
      name.className = 'result-name';
      name.textContent = st.name;
      var txt = document.createElement('div');
      txt.className = 'result-text';
      txt.textContent = out;
      body.appendChild(name);
      body.appendChild(txt);

      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'copy-btn';
      btn.textContent = 'Copy';
      btn.setAttribute('aria-label', 'Copy ' + st.name);
      btn.addEventListener('click', function () {
        copyText(out).then(function () {
          btn.textContent = 'Copied ♡';
          btn.classList.add('is-copied');
          showToast('Copied! Paste it anywhere ♡');
          setTimeout(function () {
            btn.textContent = 'Copy';
            btn.classList.remove('is-copied');
          }, 1500);
        }, function () { showToast('Could not copy. Select the text and copy it instead.'); });
      });

      li.appendChild(body);
      li.appendChild(btn);
      results.appendChild(li);
    });
  }

  symbols.forEach(function (sym) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'symbol-btn';
    b.textContent = sym;
    b.setAttribute('aria-label', 'Copy ' + sym);
    b.addEventListener('click', function () {
      copyText(sym).then(function () { showToast('Copied ' + sym); });
    });
    grid.appendChild(b);
  });

  document.querySelectorAll('.chip').forEach(function (chip) {
    chip.addEventListener('click', function () {
      document.querySelectorAll('.chip').forEach(function (c) { c.classList.remove('is-active'); });
      chip.classList.add('is-active');
      filter = chip.getAttribute('data-filter');
      render();
    });
  });

  input.addEventListener('input', render);
  clearBtn.addEventListener('click', function () { input.value = ''; input.focus(); render(); });

  render();
})();
