(function () {
  'use strict';

  // Copying is handled by site.js: any element with data-copy copies its value on click.
  var main = document.querySelector('.tool-main');
  if (!main) return;
  var tool = main.getAttribute('data-tool');

  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }

  // ----- Letter styles (same Unicode blocks as the main generator) -----
  function makeAlpha(o) {
    var ex = o.ex || {};
    return function (s) {
      return Array.from(s).map(function (ch) {
        if (ex[ch]) return ex[ch];
        var c = ch.codePointAt(0);
        if (o.U != null && c >= 65 && c <= 90) return String.fromCodePoint(o.U + c - 65);
        if (o.L != null && c >= 97 && c <= 122) return String.fromCodePoint(o.L + c - 97);
        if (o.D != null && c >= 48 && c <= 57) return String.fromCodePoint(o.D + c - 48);
        return ch;
      }).join('');
    };
  }
  var smallCapsMap = Array.from('ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ');
  var fonts = {
    plain: function (s) { return s; },
    script: makeAlpha({ U: 0x1D4D0, L: 0x1D4EA }),
    bold: makeAlpha({ U: 0x1D400, L: 0x1D41A, D: 0x1D7CE }),
    italic: makeAlpha({ U: 0x1D608, L: 0x1D622 }),
    serifItalic: makeAlpha({ U: 0x1D468, L: 0x1D482 }),
    smallcaps: function (s) {
      return Array.from(s.toLowerCase()).map(function (ch) {
        var c = ch.charCodeAt(0);
        return c >= 97 && c <= 122 ? smallCapsMap[c - 97] : ch;
      }).join('');
    }
  };

  // ----- Segmented buttons -----
  var state = {};
  main.querySelectorAll('.seg').forEach(function (seg) {
    var key = seg.getAttribute('data-seg');
    var on = seg.querySelector('.is-on');
    state[key] = on ? on.getAttribute('data-v') : '';
    seg.addEventListener('click', function (e) {
      var b = e.target.closest('.seg-btn');
      if (!b) return;
      seg.querySelectorAll('.seg-btn').forEach(function (x) { x.classList.toggle('is-on', x === b); });
      state[key] = b.getAttribute('data-v');
      update();
    });
  });

  function graphemes(s) {
    if (window.Intl && Intl.Segmenter) {
      var n = 0, it = new Intl.Segmenter(undefined, { granularity: 'grapheme' }).segment(s);
      for (var x of it) n++; // eslint-disable-line no-unused-vars
      return n;
    }
    return Array.from(s).length;
  }

  function item(text, meta) {
    return '<li><button type="button" class="out-item" data-copy="' + esc(text) + '">' +
      '<span class="out-text">' + esc(text) + '</span>' +
      (meta ? '<span class="out-meta">' + meta + '</span>' : '') +
      '<span class="out-copy">Copy</span></button></li>';
  }

  var update = function () {};

  // ----- Heart text art -----
  if (tool === 'heart-text-art') {
    // Hand-drawn heart shapes: # is a heart, . is background.
    var SHAPES = {
      s: ['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...'],
      m: ['.##...##.', '####.####', '#########', '#########', '.#######.', '..#####..', '...###...', '....#....'],
      l: ['..###...###..', '.#####.#####.', '#############', '#############', '#############', '.###########.',
          '..#########..', '...#######...', '....#####....', '.....###.....', '......#......']
    };
    var out = document.getElementById('art-out'), btn = document.getElementById('art-copy');
    update = function () {
      // Add a one-cell background border all around the shape.
      var shape = (SHAPES[state.size] || SHAPES.s).map(function (r) { return '.' + r + '.'; });
      var edge = shape[0].replace(/./g, '.');
      var rows = [edge].concat(shape, [edge]).map(function (r) {
        return Array.from(r).map(function (ch) { return ch === '#' ? state.fill : state.bg; }).join('');
      });
      var art = rows.join('\n');
      out.textContent = art;
      btn.setAttribute('data-copy', art);
    };
  }

  // ----- Bio generator -----
  if (tool === 'heart-bio-generator') {
    var nameIn = document.getElementById('bio-name'), intIn = document.getElementById('bio-int');
    var bioOut = document.getElementById('bio-out');
    var DEFAULTS = {
      cute: 'snacks, naps, cute things', aesthetic: 'coffee, books, sunsets',
      romantic: 'love, music, late night talks', minimal: 'dreamer, creator'
    };
    var T = {
      cute: [
        'ʚ♡ɞ {N} ʚ♡ɞ\n{I}',
        '꒰ {N} ꒱ ♡ {I}',
        '₊˚⊹♡ {N} ♡⊹˚₊\nsoft heart, big dreams',
        '🎀 {N} 🎀\n♡ {I} ♡',
        '{N} ♡ just here for {I1}',
        '(˶ᵔ ᵕ ᵔ˶)♡ hi, i\'m {N}'
      ],
      aesthetic: [
        '{N} ⋆｡°✩\n{I}',
        '♡ {N}\n{I} ♡',
        '˚ʚ♡ɞ˚ {N}\nliving softly',
        '{N} | {I}',
        '⊹ {N} ⊹\nin love with {I1}',
        '☾ {N} ♡ {I}'
      ],
      romantic: [
        '♥ {N} ♥\nloving life, one day at a time',
        '{N} ❥ {I}',
        '💌 {N}\nhopeless romantic ♡',
        '♡ {N} ♡\nmy heart belongs to {I1}',
        '{N} ❤︎ {I}',
        '❥ {N}\nlove deeply, laugh loudly'
      ],
      minimal: [
        '{N} ♡',
        '♡ {N}',
        '{N} · {I}',
        '{N}\n♡',
        '{N} — {I1} ♡',
        '♡ {I}'
      ]
    };
    var VIBE_FONT = { cute: 'plain', aesthetic: 'script', romantic: 'serifItalic', minimal: 'plain' };
    update = function () {
      var vibe = state.vibe || 'cute';
      var name = nameIn.value.trim() || 'Your name';
      var ints = (intIn.value.trim() || DEFAULTS[vibe]).split(',').map(function (s) { return s.trim(); }).filter(Boolean);
      var N = fonts[VIBE_FONT[vibe]](name), I = ints.join(' · '), I1 = ints[0] || 'love';
      bioOut.innerHTML = T[vibe].map(function (t) {
        var bio = t.replace(/\{N\}/g, N).replace(/\{I1\}/g, I1).replace(/\{I\}/g, I);
        return item(bio, graphemes(bio) + ' characters');
      }).join('');
    };
    nameIn.addEventListener('input', function () { update(); });
    intIn.addEventListener('input', function () { update(); });
  }

  // ----- Name decorator -----
  if (tool === 'heart-name-decorator') {
    var decIn = document.getElementById('dec-name'), decOut = document.getElementById('dec-out');
    var FRAMES = [
      '♡ {N} ♡', '♥ {N} ♥', '❤ {N} ❤', '❥ {N} ❥', 'ʚ♡ɞ {N} ʚ♡ɞ', 'ε♡з {N} ε♡з',
      '꒰ {N} ꒱ ♡', '♡ ꒰ {N} ꒱ ♡', '₊˚⊹♡ {N} ♡⊹˚₊', '⋆｡°✩ {N} ✩°｡⋆', '꧁♡ {N} ♡꧂', '꧁ {N} ꧂',
      '♡⋆ {N} ⋆♡', '❀ {N} ❀ ♡', '♡ ・ {N} ・ ♡', '💗 {N} 💗', '🎀 {N} 🎀', '♡〜 {N} 〜♡',
      '·͙⁺˚ {N} ˚⁺·͙ ♡', '➳♥ {N}', '{N} ♡ ♡ ♡', '♥‿♥ {N} ♥‿♥', '✧♡ {N} ♡✧', '⊹ {N} ⊹ ♡'
    ];
    update = function () {
      var N = fonts[state.font || 'plain'](decIn.value.trim() || 'Your name');
      decOut.innerHTML = FRAMES.map(function (f) { return item(f.replace('{N}', N)); }).join('');
    };
    decIn.addEventListener('input', function () { update(); });
  }

  // ----- Divider maker -----
  if (tool === 'heart-divider-maker') {
    var range = document.getElementById('div-n'), nVal = document.getElementById('div-n-val');
    var divOut = document.getElementById('div-out');
    update = function () {
      var n = parseInt(range.value, 10) || 3, parts = [];
      nVal.textContent = n;
      var line = state.line === ' ' ? ' ' : ' ' + state.line + ' ';
      for (var i = 0; i < n; i++) parts.push(state.sym);
      var d = parts.join(line).replace(/\s+/g, ' ').trim();
      divOut.textContent = d;
      divOut.setAttribute('data-copy', d);
    };
    range.addEventListener('input', function () { update(); });
  }

  // ----- Bio character counter -----
  if (tool === 'bio-character-counter') {
    var ta = document.getElementById('cc-text'), lim = document.getElementById('cc-limits');
    var LIMITS = [
      ['TikTok name', 30], ['TikTok bio', 80], ['Instagram name', 30], ['Instagram bio', 150],
      ['WhatsApp name', 25], ['WhatsApp About', 139], ['Facebook bio', 101], ['X (Twitter) bio', 160]
    ];
    update = function () {
      var s = ta.value, g = graphemes(s), u = s.length;
      document.getElementById('cc-chars').textContent = g;
      document.getElementById('cc-units').textContent = u;
      document.getElementById('cc-words').textContent = (s.trim().match(/\S+/g) || []).length;
      document.getElementById('cc-lines').textContent = s ? s.split('\n').length : 0;
      lim.innerHTML = LIMITS.map(function (l) {
        var max = l[1], cls, label;
        if (u <= max) { cls = 'ok'; label = 'Fits'; }
        else if (g <= max) { cls = 'warn'; label = 'May not fit'; }
        else { cls = 'bad'; label = (g - max) + ' too many'; }
        var pct = Math.min(100, Math.round(u / max * 100));
        return '<li class="cc-' + cls + '"><div class="cc-row"><span>' + l[0] + '</span><span>' +
          g + ' / ' + max + ' · <b>' + label + '</b></span></div><div class="cc-bar"><span style="width:' + pct + '%"></span></div></li>';
      }).join('');
    };
    ta.addEventListener('input', function () { update(); });
  }

  update();
})();
