(function () {
  var D = window.IL, $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // hero: touching the window fires one flash. A single soft pulse, at most once a second.
  var hero = $('.il-hero'), last = 0;
  function flash() {
    var n = Date.now(); if (n - last < 1200) return; last = n;
    hero.classList.remove('lit'); void hero.offsetWidth; hero.classList.add('lit');
  }
  $('.il-stage').addEventListener('click', flash);
  if (!calm) setTimeout(flash, 1100); // one flash on arrival, so the page shows what it does

  // skin section
  var svg = $('#skin'), HC = ['#1E1714', '#5A3A24', '#E3CC8E', '#C4591F', '#D9DBDD'], X = [110, 180, 250, 320, 390, 460, 530], gone = [.42, .74, .55, .92, .64, .86, .48]; // share of the sessions after which each hair has gone; its pore closes next
  var hc = 0, chosen = false, sess = $('#sess'), say = $('#say'), t1, t2, t3, at = 0, raf;
  function clamp(n) { return Math.max(0, Math.min(1, n)); }
  function draw() {
    var s = at / 4, dark = hc < 2, h = '';
    h += '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0C2AE"/><stop offset="1" stop-color="#DE9A87"/></linearGradient><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#8FC4FF" stop-opacity="0"/></linearGradient><radialGradient id="r"><stop offset="0" stop-color="#FFB25E"/><stop offset="1" stop-color="#FF7A2E" stop-opacity="0"/></radialGradient></defs>';
    h += '<rect y="190" width="640" height="330" fill="url(#g)"/><path d="M0 190q40-12 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0v34q-40 12-80 0t-80 0-80 0-80 0-80 0-80 0-80 0-80 0z" fill="#F7D7C6"/><rect y="452" width="640" height="68" fill="#F3CF9A"/>';
    X.forEach(function (x, i) {
      var k = dark ? clamp(1 - s / gone[i]) : 1, q = dark ? 1 - clamp((s - gone[i] * .76) / .3) : 1, w = 2 + 7 * k, top = 174 + 176 * (1 - k);
      if (q > .02) {
        h += '<g transform="translate(' + x + ' 0) scale(' + q + ' 1)" opacity="' + Math.min(1, q * 1.6) + '"><path d="M-13 200C-11 300-20 352-17 380a17 17 0 0 0 34 0C20 352 11 300 13 200z" fill="#CF8573" opacity=".55"/><ellipse cy="199" rx="15" ry="6" fill="#B96C5C" opacity=".6"/></g>';
      }
      if (k > .02) {
        h += '<circle class="heat" cx="' + x + '" cy="378" r="' + (26 + 16 * k) + '" fill="url(#r)"/>';
        h += '<g opacity="' + Math.min(1, k * 2.5) + '" fill="' + HC[hc] + '" stroke="rgba(60,30,20,.25)" stroke-width="' + (dark ? 0 : 1) + '"><rect x="' + (x - w / 2) + '" y="' + top + '" width="' + w + '" height="' + (376 - top) + '" rx="' + w / 2 + '"/><ellipse cx="' + x + '" cy="378" rx="' + (3 + 9 * k) + '" ry="' + (4 + 12 * k) + '"/></g>';
      }
    });
    h += '<path class="beam" d="M170 128H470L560 420H80z" fill="url(#b)"/>';
    h += '<g><path d="M150 0h340v64c0 34-22 60-56 60H206c-34 0-56-26-56-60z" fill="#FBFAF7"/><path d="M150 52h340v12c0 34-22 60-56 60H206c-34 0-56-26-56-60z" fill="#8CC3E2"/><rect class="lamp" x="222" y="98" width="196" height="22" rx="5" fill="#3E4A8C"/></g>';
    svg.innerHTML = h;
  }
  // ease the drawing to the chosen session
  function go(to) {
    cancelAnimationFrame(raf); var from = at, t0 = 0;
    if (calm) { at = to; draw(); return; }
    (function step(n) { if (n) { t0 = t0 || n; var u = clamp((n - t0) / 900); at = from + (to - from) * u * (2 - u); draw(); if (u === 1) return; } raf = requestAnimationFrame(step); })();
  }
  $$('input[name=demo]').forEach(function (r) { r.addEventListener('change', function () { hc = +r.value; chosen = true; sess.disabled = hc > 1; clearTimeout(t3); cancelAnimationFrame(raf); sess.value = at = 0; say.textContent = D.idle; say.className = 'il-say'; draw(); }); });
  $('input[name=demo]').checked = true;
  $('#fire').addEventListener('click', function () {
    clearTimeout(t1); clearTimeout(t2); svg.setAttribute('class', 'on' + (hc < 2 ? ' hot' : ''));
    t1 = setTimeout(function () { svg.setAttribute('class', hc < 2 ? 'hot' : ''); }, 420);
    t2 = setTimeout(function () { svg.setAttribute('class', ''); }, 2400);
    // each flash on dark hair counts as one more session
    if (hc < 2 && +sess.value < 4) { sess.value = +sess.value + 1; clearTimeout(t3); t3 = setTimeout(function () { go(+sess.value); }, 650); }
    say.textContent = hc < 2 ? (sess.value === '4' ? D.done : D.good) : D.bad; say.className = 'il-say ' + (hc < 2 ? 'ok' : 'no');
  });
  sess.addEventListener('input', function () { clearTimeout(t3); go(+sess.value); say.textContent = sess.value === '4' ? D.done : D.idle; say.className = 'il-say' + (sess.value === '4' ? ' ok' : ''); }); draw();

  // Classic / Deluxe (phones show one at a time)
  var cmp = $('.il-cmp');
  $$('.il-tabs button').forEach(function (b) { b.addEventListener('click', function () { cmp.dataset.m = b.dataset.m; $$('.il-tabs button').forEach(function (q) { q.setAttribute('aria-pressed', q === b); }); }); });

  // suitability: runs here only. Nothing about skin, hair or health goes into the link.
  var form = $('#fit'), none = $('#none'), out = $('#verdict'), order = $('#order'), link = $('#order-wa'), state = '';
  function verdict() {
    var sk = $('input[name=skin]:checked'), ha = $('input[name=hair]:checked'), co = $$('input[name=cond]:checked').length;
    if (co) return 'cond';
    if (sk && sk.value === '5') return 'skin';
    if (ha && +ha.value > 1) return 'hair';
    if (!sk || !ha || !none.checked) return '';
    return sk.value === '4' ? 'care' : 'yes';
  }
  function show() {
    state = verdict(); out.className = 'il-verdict ' + state; out.textContent = '';
    if (state) { var b = document.createElement('b'); b.textContent = D[state][0]; out.appendChild(b); }
    var p = document.createElement('p'); p.textContent = state ? D[state][1] : D.wait; out.appendChild(p);
    order.hidden = !(state === 'yes' || state === 'care'); href();
  }
  function href() {
    var m = $('#model').value, c = $('#city').value.trim(), L = [D.msg];
    if (m) L.push(D.mModel + ': iLight ' + m); if (c) L.push(D.mCity + ': ' + c); if (D.fit[state]) L.push(D.fit[state]);
    link.href = 'https://wa.me/' + D.wa + '?text=' + encodeURIComponent(L.join('\n'));
  }
  form.addEventListener('change', function (ev) {
    if (ev.target === none && none.checked) $$('input[name=cond]').forEach(function (c) { c.checked = false; });
    if (ev.target.name === 'cond' && ev.target.checked) none.checked = false;
    show();
  });
  $('#city').addEventListener('input', href);
  form.reset();

  // what is in the box
  var bs = $('.il-boxsay');
  $$('.il-boxpic button').forEach(function (b, i) {
    b.addEventListener('click', function () { $$('.il-boxpic button').forEach(function (q) { q.classList.toggle('on', q === b); }); bs.textContent = ''; var s = document.createElement('b'); s.textContent = b.dataset.a; bs.appendChild(s); bs.appendChild(document.createTextNode(' ' + b.dataset.b)); });
    if (!i) b.classList.add('on');
  });

  // short clips play only while visible; the bottom bar shows once the hero button has gone
  if (window.IntersectionObserver) {
    if (!calm) { var v = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { threshold: .4 }); $$('.il-steps video').forEach(function (x) { v.observe(x); }); }
    var bar = $('.il-bar'), seen = {}, o = new IntersectionObserver(function (es) { es.forEach(function (x) { seen[x.target.className] = x.isIntersecting; }); bar.classList.toggle('on', !Object.keys(seen).some(function (k) { return seen[k]; })); });
    [$('.il-hero'), $('.il-lab'), $('#fire'), $('.il-buy'), $('.il-check')].forEach(function (x) { o.observe(x); });
  }

  // count contact taps by button, never by answer
  $$('[data-wa]').forEach(function (a) { a.addEventListener('click', function () {
    var w = a.getAttribute('data-wa');
    try { gtag('event', 'ilight_contact', { button: w }); } catch (e) {}
    try { window.sihtakAI.trackEvent({ name: 'ilight_contact' }, { button: w }); } catch (e) {}
  }); });
  // film: plays silently while visible; a tap anywhere on it starts it again with sound
  var film = $('.il-player video'), snd = $('.il-sound'), quiet = true;
  function counted() { try { gtag('event', 'ilight_film'); } catch (e) {} }
  film.controls = false; snd.hidden = false;
  if (!calm && window.IntersectionObserver) {
    film.muted = true; film.loop = true;
    new IntersectionObserver(function (es) { es.forEach(function (x) {
      if (!quiet) return;
      if (x.isIntersecting) { var p = film.play(); if (p) p.catch(function () {}); } else film.pause();
    }); }, { threshold: .35 }).observe(film);
  }
  snd.addEventListener('click', function () {
    quiet = false; snd.hidden = true; film.loop = false; film.muted = false; film.controls = true; film.currentTime = 0;
    var p = film.play(); if (p) p.catch(function () {}); film.focus(); counted();
  });
  // short clips: a tap plays or pauses, which is the only way to see them when the device has animation switched off
  $$('.il-steps video').forEach(function (x) { x.style.cursor = 'pointer'; x.addEventListener('click', function () { if (x.paused) { var p = x.play(); if (p) p.catch(function () {}); } else x.pause(); }); });
})();
