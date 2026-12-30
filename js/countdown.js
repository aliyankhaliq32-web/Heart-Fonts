// Homepage countdown to the next occasion, using the visitor's own clock.
// Shown from 60 days before an occasion until the end of that day.
(function () {
  'use strict';
  var box = document.getElementById('countdown');
  if (!box) return;
  var DAY = 86400000, SHOW_DAYS = 60;

  // To link an occasion to a new page, change its url and link text here.
  function newYear(y) {
    return {
      date: new Date(y, 0, 1), soon: 'New Year ' + y + ' is in', today: 'Happy New Year ' + y + ' ♡',
      url: y === 2027 ? 'blog/happy-new-year-2027-wishes-captions.html' : 'tools/heart-caption-generator.html',
      link: y === 2027 ? 'Copy New Year wishes' : 'Find a caption'
    };
  }
  function valentine(y) {
    return {
      date: new Date(y, 1, 14), soon: 'Valentine\u2019s Day is in', today: 'Happy Valentine\u2019s Day ♡',
      url: y === 2027 ? 'blog/valentines-day-2027-messages-captions.html' : 'tools/love-letter-generator.html',
      link: y === 2027 ? 'Copy Valentine messages' : 'Write a love letter'
    };
  }

  function current(now) {
    var y = now.getFullYear();
    var list = [newYear(y), valentine(y), newYear(y + 1)];
    for (var i = 0; i < list.length; i++) {
      var d = list[i].date;
      if (now < new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1)) {
        return d - now <= SHOW_DAYS * DAY ? list[i] : null;
      }
    }
    return null;
  }

  var label = box.querySelector('.cd-label');
  var time = box.querySelector('.cd-time');
  var link = box.querySelector('.cd-link');
  var units = ['days', 'hrs', 'min', 'sec'].map(function (u) {
    var s = document.createElement('span'), b = document.createElement('b');
    s.appendChild(b);
    s.appendChild(document.createTextNode(u));
    time.appendChild(s);
    return b;
  });

  function tick() {
    var now = new Date();
    var ev = current(now);
    box.hidden = !ev;
    if (ev) {
      var left = Math.max(0, Math.ceil((ev.date - now) / 1000));
      var text = left ? ev.soon : ev.today;
      if (label.textContent !== text) {
        label.textContent = text;
        link.textContent = ev.link + ' →';
        box.href = ev.url;
        time.hidden = !left;
      }
      [Math.floor(left / 86400), Math.floor(left / 3600) % 24, Math.floor(left / 60) % 60, left % 60]
        .forEach(function (n, i) { units[i].textContent = (n < 10 ? '0' : '') + n; });
    }
    setTimeout(tick, 1000 - (Date.now() % 1000));
  }
  tick();
})();
