(function () {
  var $ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  // tick boxes, remembered in this browser
  var KEY = 'quest-brians-journey-found', found = {};
  try { found = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  function show() {
    $('.check input').forEach(function (b) { b.checked = !!found[b.dataset.key]; });
    $('.pin').forEach(function (p) { p.classList.toggle('done', !!found[p.dataset.key]); });
    ['spirit', 'chest'].forEach(function (k) { document.getElementById('n-' + k).textContent = Object.keys(found).filter(function (x) { return x.indexOf(k + '-') === 0; }).length; });
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(found)); } catch (e) {} show(); }
  $('.check input').forEach(function (b) { b.addEventListener('change', function () { if (b.checked) found[b.dataset.key] = 1; else delete found[b.dataset.key]; save(); }); });
  document.getElementById('reset').addEventListener('click', function () { if (confirm('Clear all ticks?')) { found = {}; save(); } });
  show();
  // enlarge maps
  $('.pic').forEach(function (p) { p.addEventListener('click', function () { p.classList.toggle('zoom'); }); });
  // links into closed parts open them
  function open() { var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1))); if (!t) return; for (var e = t; e; e = e.parentElement) if (e.tagName === 'DETAILS') e.open = true; t.scrollIntoView(); }
  addEventListener('hashchange', open); open();
  // where am I
  var links = $('nav > a[href^="#"]').slice(1), parts = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  function mark() { var n = 0; parts.forEach(function (p, i) { if (p.getBoundingClientRect().top < 160) n = i; }); links.forEach(function (a, i) { a.classList.toggle('on', i === n); }); }
  addEventListener('scroll', mark, { passive: true }); mark();
  // search
  var index = $('[data-search]').map(function (e) { if (!e.id) e.id = 'f-' + Math.random().toString(36).slice(2); return { t: e.dataset.search, id: e.id, w: e.closest('.part').querySelector('h2').textContent }; })
    .concat($('main h3[id], main h4[id], .place').filter(function (e) { return !e.closest('.doc'); }).map(function (e) { return { t: (e.querySelector('h3') || e).textContent, id: e.id, w: e.closest('.part').querySelector('h2').textContent }; }));
  var q = document.getElementById('q'), hits = document.getElementById('hits');
  q.addEventListener('input', function () {
    var s = q.value.trim().toLowerCase(); hits.textContent = ''; if (s.length < 2) return;
    index.filter(function (x) { return x.t.toLowerCase().indexOf(s) >= 0; }).sort(function (a, b) { return a.t.toLowerCase().indexOf(s) - b.t.toLowerCase().indexOf(s); }).slice(0, 12).forEach(function (x) {
      var li = document.createElement('li'), a = document.createElement('a'), w = document.createElement('small'); a.href = '#' + x.id; a.textContent = x.t + ' '; w.textContent = x.w; a.appendChild(w); li.appendChild(a); hits.appendChild(li);
    });
    if (!hits.children.length) { var n = document.createElement('li'); n.textContent = 'Nothing found'; hits.appendChild(n); }
  });
})();
