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

  // Shared helpers for the tools below.
  function cap(s) { s = s.trim(); return s ? s.charAt(0).toUpperCase() + s.slice(1).toLowerCase() : s; }
  function val(id, fallback) { var v = document.getElementById(id).value.trim(); return v || fallback; }
  function listen(ids) { ids.forEach(function (id) { document.getElementById(id).addEventListener('input', function () { update(); }); }); }
  function fill(id, arr, meta) {
    var seen = {};
    document.getElementById(id).innerHTML = arr.filter(function (x) {
      if (!x || seen[x]) return false; seen[x] = 1; return true;
    }).map(function (x) { return item(x, meta ? meta(x) : ''); }).join('');
  }

  // ----- Love letter generator -----
  if (tool === 'love-letter-generator') {
    var LETTERS = {
      sweet: [
        'Dear {T} ♡\n\nYou make ordinary days feel special. Thank you for every smile, every laugh, and every little moment we share. I\'m so lucky to have you.\n\nLove always,\n{F} ♥',
        'Hi {T} ♡\n\nJust a little note to say you\'re on my mind again. You make everything brighter, and I hope you know how much you mean to me.\n\nYours,\n{F} 💕',
        '{T},\n\nIf I could give you one thing, it would be the ability to see yourself through my eyes. Then you\'d know how truly special you are ♡\n\n{F}'
      ],
      romantic: [
        'My dearest {T} ♥\n\nFrom the moment you came into my life, everything changed. My favorite place is next to you, and my favorite moments are the ones we share. I love you more every day.\n\nForever yours,\n{F} ❤️',
        '{T} ♡\n\nYou are my calm, my joy, and my home. With you, even the simplest day feels like something worth remembering. Thank you for loving me.\n\nAll my love,\n{F} 💞',
        'To my love, {T} ❥\n\nEvery love song makes sense now. You\'re the first thought in my morning and the last one before I sleep. I\'m all yours.\n\n{F} ♥'
      ],
      funny: [
        'Dear {T} ♡\n\nYou\'re the only person I\'d share my last slice of pizza with. Okay, maybe half of it. That\'s true love 🍕♥\n\nLove,\n{F}',
        '{T},\n\nI love you more than coffee. Please don\'t tell the coffee ☕♡\n\nYours (and the coffee\'s),\n{F}',
        'Hey {T} ♡\n\nThanks for putting up with my weird jokes, my bad singing, and my snack thieving. You\'re stuck with me now 💕\n\n{F}'
      ],
      distance: [
        'Dear {T} ♡\n\nThe miles between us are long, but they can\'t touch what we have. I count the days until I can hold you again. Until then, you\'re always in my heart.\n\nMissing you,\n{F} 💌',
        '{T} ♥\n\nSame moon, same stars, different places. Every time I look up, I think of you. Distance is just a test, and we\'re passing it together.\n\nLove,\n{F} 🌙',
        'Hi {T} ♡\n\nI wish I could teleport to you right now. Since I can\'t, here\'s a letter full of love instead. Soon, this distance will be just a memory.\n\nYours always,\n{F} 💕'
      ]
    };
    update = function () {
      var F = val('lt-from', 'Me'), T = val('lt-to', 'You');
      fill('lt-out', LETTERS[state.tone || 'sweet'].map(function (t) { return t.replace(/\{F\}/g, F).replace(/\{T\}/g, T); }));
    };
    listen(['lt-from', 'lt-to']);
  }

  // ----- Heart emoji meanings (search filter) -----
  if (tool === 'heart-emoji-meanings') {
    var search = document.getElementById('em-search');
    var cards = Array.prototype.slice.call(document.querySelectorAll('.emoji-card'));
    update = function () {
      var q = search.value.trim().toLowerCase(), shown = 0;
      cards.forEach(function (c) {
        var ok = !q || c.getAttribute('data-k').indexOf(q) > -1;
        c.hidden = !ok; if (ok) shown++;
      });
      document.getElementById('em-empty').hidden = shown > 0;
    };
    search.addEventListener('input', function () { update(); });
  }

  // ----- Love calculator (just for fun, same names = same score) -----
  if (tool === 'love-calculator') {
    var ring = document.getElementById('lc-ring'), lcCopy = document.getElementById('lc-copy');
    update = function () {
      var a = val('lc-a', 'You'), b = val('lc-b', 'Me');
      var key = [a.toLowerCase(), b.toLowerCase()].sort().join('♥'), h = 7;
      for (var i = 0; i < key.length; i++) h = (h * 31 + key.charCodeAt(i)) % 100003;
      var p = 40 + (h % 61);
      var msg = p >= 90 ? 'A perfect match! 💞' : p >= 75 ? 'Sweet sparks are flying ✨' : p >= 60 ? 'Lots of love here ♡' : 'A friendship with potential 🌱';
      document.getElementById('lc-pct').textContent = p + '%';
      document.getElementById('lc-msg').textContent = msg;
      ring.style.setProperty('--p', p);
      var line = a + ' ♥ ' + b + ' = ' + p + '% ' + (p >= 75 ? '💕' : '♡');
      document.getElementById('lc-line').textContent = line;
      lcCopy.setAttribute('data-copy', line);
    };
    listen(['lc-a', 'lc-b']);
  }

  // ----- Couple name generator -----
  if (tool === 'couple-name-generator') {
    var VOWELS = 'aeiouy';
    function isV(c) { return VOWELS.indexOf(c) > -1; }
    // Join the start of one name to the end of the other where a vowel meets a
    // consonant (Sa|dam, Sar|am), which usually sounds natural.
    function blends(a, b) {
      var A = a.toLowerCase(), B = b.toLowerCase(), good = [], ok = [];
      var target = (A.length + B.length) / 2 + 1;
      for (var i = 2; i < A.length + 1; i++) {
        for (var j = 1; j < B.length - 1; j++) {
          var p = A.slice(0, i), q = B.slice(j), s = p + q;
          if (s.length < 4 || s === A || s === B || /(.)\1\1/.test(s)) continue;
          var x = p.charAt(p.length - 1), y = q.charAt(0);
          if (x === y) continue;
          (isV(x) !== isV(y) ? good : ok).push(s);
        }
      }
      var byLen = function (u, v) { return Math.abs(u.length - target) - Math.abs(v.length - target); };
      return good.sort(byLen).concat(ok.sort(byLen)).map(cap);
    }
    update = function () {
      var a = cap(val('cn-a', 'Sara')), b = cap(val('cn-b', 'Adam'));
      var mixed = blends(a, b).slice(0, 5).concat(blends(b, a).slice(0, 5));
      fill('cn-blend', mixed);
      fill('cn-hearts', [a + ' ♡ ' + b, a + ' & ' + b + ' 💕', '♥ ' + a + ' + ' + b + ' ♥', 'ʚ♡ɞ ' + a + ' & ' + b, a + ' ❥ ' + b,
        (mixed[0] || a + b) + ' 💞', '#' + (mixed[0] || a + b).toLowerCase(), b + ' ♡ ' + a]);
    };
    listen(['cn-a', 'cn-b']);
  }

  // ----- Heart username generator -----
  if (tool === 'heart-username-generator') {
    update = function () {
      var n = val('un-name', 'Sara'), w = val('un-word', 'love');
      var N = cap(n), lo = n.toLowerCase().replace(/[^a-z0-9]/g, '') || 'sara', wl = w.toLowerCase().replace(/[^a-z0-9]/g, '') || 'love';
      fill('un-display', ['♡ ' + N + ' ♡', N + ' ♥', 'ʚ♡ɞ ' + N, '꒰ ' + N + ' ꒱ ♡', N + ' 💕', '♡ ' + fonts.script(N) + ' ♡',
        fonts.smallcaps(N) + ' ♡', '❥ ' + N, N + ' ' + w + ' ♡', '₊˚⊹♡ ' + N, fonts.bold(N) + ' ♥', N + ' ✧♡']);
      fill('un-handles', [lo + '.' + wl, 'its' + lo, lo + '_' + wl, wl + 'ly' + lo, 'heartof' + lo, lo + '.xo', lo + 'hearts',
        'little.' + lo, lo + '_x', 'by' + lo, lo + '.daily', 'just.' + lo].map(function (s) { return '@' + s.slice(0, 24); }));
    };
    listen(['un-name', 'un-word']);
  }

  // ----- Heart caption generator -----
  if (tool === 'heart-caption-generator') {
    var CAPS = {
      selfie: ['main character energy ♡', 'soft days, soft heart 💗', 'smiling because I can ♡', 'just me, being me ✨♡', 'good light, good mood ♥', 'catch flights, not feelings… okay maybe both ♡', 'a little bit of sunshine ☀️♡', 'feeling cute today 🎀'],
      couple: ['you & me, always ♡', 'my favorite person 💕', 'home is wherever you are ♥', 'falling for you every day 💞', 'two hearts, one story ♡', 'my person, my peace 🤍', 'better together ♡', 'still my favorite hello ❤️'],
      friends: ['friends who feel like family 💛', 'my people ♡', 'laughing till it hurts 😂♡', 'best friends, best memories 💕', 'side by side or miles apart ♡', 'the best kind of crazy ✨♡', 'real ones only 💛', 'thank you for being you ♡'],
      birthday: ['another year, another blessing ♡', 'birthday mood: grateful 🎂♡', 'cheers to me ✨♥', 'leveling up today 🎉♡', 'wishes, cake, and lots of love 💕', 'born to sparkle ✨♡', 'happy birthday to me 🎀♡', 'older, wiser, still cute ♡'],
      family: ['where life begins and love never ends ♡', 'family first, always 💛', 'my forever people ♥', 'love you to the moon and back 🌙♡', 'home sweet home ♡', 'roots and wings 🤍', 'grateful for these ones ♡', 'family: my favorite place 💕'],
      valentine: ['be mine? 💘', 'all you need is love ♡', 'my valentine, every day 💝', 'love is in the air ♥', 'xoxo ♡', 'you stole my heart 💕', 'happy valentine\'s day ❤️', 'my heart is yours ♡']
    };
    update = function () { fill('cap-out', CAPS[state.occ || 'selfie']); };
  }

  // ----- Heart text repeater -----
  if (tool === 'heart-text-repeater') {
    var rpN = document.getElementById('rp-n');
    update = function () {
      var t = document.getElementById('rp-text').value || '♡', n = parseInt(rpN.value, 10) || 1;
      var sep = state.sep === '\\n' ? '\n' : state.sep, parts = [];
      document.getElementById('rp-n-val').textContent = n;
      for (var i = 0; i < n; i++) parts.push(t);
      var out = parts.join(sep);
      document.getElementById('rp-out').textContent = out;
      document.getElementById('rp-count').textContent = graphemes(out) + ' characters';
      document.getElementById('rp-copy').setAttribute('data-copy', out);
    };
    listen(['rp-text']);
    rpN.addEventListener('input', function () { update(); });
  }

  // ----- Heart text frame -----
  if (tool === 'heart-text-frame') {
    update = function () {
      var lines = document.getElementById('fr-text').value.split('\n').map(function (l) { return l.trim(); }).filter(Boolean);
      if (!lines.length) lines = ['your text here'];
      var f = state.frame || 'arch', out;
      if (f === 'arch') out = ['╭─── ♡ ───╮'].concat(lines.map(function (l) { return '  ' + l; }), ['╰─── ♡ ───╯']);
      else if (f === 'line') out = ['♡ ━━━━━━━━ ♡'].concat(lines, ['♡ ━━━━━━━━ ♡']);
      else if (f === 'cute') out = ['ʚ♡ɞ ・・・・・ ʚ♡ɞ'].concat(lines.map(function (l) { return '  ' + l; }), ['ʚ♡ɞ ・・・・・ ʚ♡ɞ']);
      else if (f === 'stars') out = ['⋆｡°✩ ♡ ✩°｡⋆'].concat(lines, ['⋆｡°✩ ♡ ✩°｡⋆']);
      else out = lines.map(function (l) { return '♡ ' + l; });
      var text = out.join('\n');
      document.getElementById('fr-out').textContent = text;
      document.getElementById('fr-copy').setAttribute('data-copy', text);
    };
    listen(['fr-text']);
  }

  // ----- Love quotes (written for Heart Fonts) -----
  if (tool === 'love-quotes') {
    var QUOTES = {
      love: ['Love isn\'t found in perfect moments, it\'s found in shared ones ♡', 'You are my favorite kind of ordinary ♥', 'Some hearts just understand each other 💞', 'With you, even quiet feels like music ♡', 'My heart chose you, and it keeps choosing you every day ❤️', 'Love is a hundred little things done with care ♡', 'You\'re the reason I believe in soft days 💕', 'Every road feels shorter when you walk it with me ♥'],
      friends: ['Good friends make the bad days lighter ♡', 'A real friend knows your story and stays for the next chapter 💛', 'Friendship is the family we get to choose ♡', 'Same laugh, same weird, same heart 💕', 'You + me = the best kind of chaos ✨♡', 'Distance means nothing when the friendship is real 💛', 'Thank you for being my safe place ♡', 'Friends are the sunshine in the cloudy parts of life ☀️♡'],
      self: ['Be gentle with yourself, you\'re still growing ♡', 'You are enough, exactly as you are 🤍', 'Love yourself loudly ♥', 'Your heart deserves the same kindness you give others ♡', 'Bloom at your own pace 🌸♡', 'Choose yourself, every single time 💗', 'You are your own soft place to land ♡', 'Small steps still move you forward ✨♡'],
      miss: ['Missing you is my heart\'s favorite habit ♡', 'Same sky, different places, one heart 🌙♥', 'Every song reminds me of you 💕', 'Counting the days until I see you again ♡', 'Miles apart, but never far from my heart 💞', 'You\'re in every thought I didn\'t plan ♡', 'Wish you were here, right now, right next to me ♥', 'Distance is temporary, love is not 💌'],
      day: ['Good morning ☀️ sending you a heart to start your day ♡', 'Wake up, smile, and remember you\'re loved 💕', 'Rise and shine, sunshine ♡', 'A new day, a new chance to be happy ☀️♥', 'Good night 🌙 sweet dreams and soft hearts ♡', 'Sleep well, you did your best today 💗', 'Sending you a goodnight hug and a little heart ♡', 'Close your eyes, tomorrow is full of love 🌙♥']
    };
    update = function () { fill('q-out', QUOTES[state.cat || 'love']); };
  }

  // ----- Relationship day counter -----
  if (tool === 'relationship-day-counter') {
    var dateIn = document.getElementById('rc-date');
    var today = new Date(); today.setHours(0, 0, 0, 0);
    if (!dateIn.value) {
      var d0 = new Date(today); d0.setFullYear(d0.getFullYear() - 1); d0.setDate(d0.getDate() - 45);
      dateIn.value = d0.getFullYear() + '-' + String(d0.getMonth() + 1).padStart(2, '0') + '-' + String(d0.getDate()).padStart(2, '0');
    }
    dateIn.max = today.getFullYear() + '-' + String(today.getMonth() + 1).padStart(2, '0') + '-' + String(today.getDate()).padStart(2, '0');
    update = function () {
      var parts = dateIn.value.split('-').map(Number);
      if (parts.length !== 3 || !parts[0]) return;
      var start = new Date(parts[0], parts[1] - 1, parts[2]);
      var days = Math.round((today - start) / 864e5);
      if (days < 0) days = 0;
      var y = today.getFullYear() - start.getFullYear(), m = today.getMonth() - start.getMonth(), d = today.getDate() - start.getDate();
      if (d < 0) { m--; d += new Date(today.getFullYear(), today.getMonth(), 0).getDate(); }
      if (m < 0) { y--; m += 12; }
      if (days === 0) { y = 0; m = 0; d = 0; }
      document.getElementById('rc-days').textContent = days.toLocaleString();
      document.getElementById('rc-weeks').textContent = Math.floor(days / 7).toLocaleString();
      document.getElementById('rc-months').textContent = (y * 12 + m).toLocaleString();
      document.getElementById('rc-years').textContent = y;
      var next100 = (Math.floor(days / 100) + 1) * 100;
      var anniv = new Date(start); anniv.setFullYear(start.getFullYear() + y + 1);
      var toAnniv = Math.round((anniv - today) / 864e5);
      document.getElementById('rc-next').innerHTML = '♡ Next milestone: <b>' + next100.toLocaleString() + ' days</b> in ' + (next100 - days) + ' days · Next anniversary in <b>' + toAnniv + ' days</b>';
      var a = document.getElementById('rc-a').value.trim(), b = document.getElementById('rc-b').value.trim();
      var who = a && b ? a + ' & ' + b : a || b ? (a || b) + ' & me' : 'us';
      function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
      var span = [y ? plural(y, 'year') : '', m ? plural(m, 'month') : '', d ? plural(d, 'day') : ''].filter(Boolean).join(', ') || 'Day one';
      fill('rc-out', [
        '💕 ' + who + ' · ' + days.toLocaleString() + ' days together',
        '♡ ' + span + ' of ' + who + ' ♡',
        days.toLocaleString() + ' days of loving you ❤️',
        'ʚ♡ɞ ' + Math.floor(days / 7).toLocaleString() + ' weeks and counting ʚ♡ɞ',
        'Together since ' + start.toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' }) + ' ♥'
      ]);
    };
    listen(['rc-date', 'rc-a', 'rc-b']);
  }

  update();
})();
