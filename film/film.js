/* Sihtak film. Every frame is a pure function of t (seconds): render(t).
   96 bpm, one beat = 0.625 s, 32 beats = 20 s; every cut lands on a beat.
   ?lang=ar (default) or ?lang=en. ?t=<seconds> renders one still. */
(function () {
  "use strict";
  var LANG = (new URLSearchParams(location.search).get("lang") || "ar") === "en" ? "en" : "ar";
  var B = 0.625;
  var DURATION = 32 * B;

  var T = {
    ar: {
      q: "ماذا يعني هذا؟",
      name: "صحتك",
      sub: "تطبيق صحي مجاني | بالعربية والإنجليزية",
      c3: "صوّر الورقة، | واقرأ كل نتيجة.",
      a1: "سكر الدم الصيامي", a2: "السكر التراكمي", a3: "الكوليسترول الضار",
      a4: "الخضاب (الهيموغلوبين)", a5: "الهرمون المنبّه للدرق", a6: "فيتامين د",
      ok: "ضمن النطاق", near: "قريبة من الحد", out: "خارج النطاق",
      illus: "مثال توضيحي. صحتك يشرح ويذكّر، والتشخيص لطبيبك.",
      c4: "تذكيرٌ بكل جرعة، في وقتها.",
      appname: "صحتك", now: "الآن",
      n4t: "حان موعد جرعة المساء", n4s: "ميتفورمين 850 ملغ · مع الطعام",
      took: "أخذتُ الجرعة", taken: "أُخذت الجرعة في 21:02",
      streak: "جرعاتك منتظمة منذ أسبوعين",
      c5: "وعائلتك في مكان واحد.",
      mum: "أمي · جرعة الظهر", mumt: "أُخذت في 13:05. موعدها القادم 21:00.",
      free: "مجاناً للجميع، وبلا إعلانات."
    },
    en: {
      q: "What does | that mean?",
      name: "Sihtak",
      sub: "A free health app | in Arabic and English",
      c3: "Photograph the sheet. | Read every result.",
      a1: "Fasting blood sugar", a2: "Average blood sugar, 2 to 3 months", a3: "LDL, the cholesterol that builds up",
      a4: "Haemoglobin, carries oxygen", a5: "Thyroid-stimulating hormone", a6: "Vitamin D",
      ok: "In range", near: "Near the limit", out: "Out of range",
      illus: "Illustration. Sihtak explains and reminds; diagnosis stays with your doctor.",
      c4: "A reminder for | every dose, on time.",
      appname: "Sihtak", now: "now",
      n4t: "Time for your evening dose", n4s: "Metformin 850 mg · with food",
      took: "I've taken it", taken: "Taken at 21:02",
      streak: "Every dose kept for two weeks",
      c5: "Your family, in one place.",
      mum: "Mum · midday dose", mumt: "Taken at 13:05. Next one at 21:00.",
      free: "Free for everyone, with no ads."
    }
  }[LANG];

  document.documentElement.lang = LANG;
  document.documentElement.dir = LANG === "ar" ? "rtl" : "ltr";
  document.title = T.name + " film";

  // Captions are split into words so they can arrive one after another.
  Array.prototype.forEach.call(document.querySelectorAll("[data-k]"), function (el) {
    var s = T[el.getAttribute("data-k")];
    if (el.classList.contains("cap")) {
      el.innerHTML = s.split(" ").map(function (w) { return w === "|" ? "<br>" : '<span class="w">' + w + "</span>"; }).join(" ");
    } else {
      // the strings are the constants above; "|" is a deliberate line break
      el.innerHTML = s.split(" | ").join("<br>");
    }
  });
  Array.prototype.forEach.call(document.querySelectorAll("img[data-src]"), function (img) {
    img.src = "/images/home/screens/" + LANG + "/" + img.getAttribute("data-src") + ".webp";
  });

  // ---- helpers -----------------------------------------------------------
  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function p(t, a, b) { return clamp((t - a) / (b - a)); }
  function out3(x) { return 1 - Math.pow(1 - x, 3); }
  function inout(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
  function back(x) { var c = 1.6; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }
  function $(s) { return document.querySelector(s); }
  function $$(s) { return Array.prototype.slice.call(document.querySelectorAll(s)); }
  var RTL = LANG === "ar";
  var side = RTL ? -1 : 1; // +1 = towards the end of the line in LTR

  // Arrival: opacity, rise and de-blur, all from one progress value.
  function arrive(el, k, rise, extra) {
    var e = out3(k);
    el.style.opacity = k <= 0 ? 0 : Math.min(1, k * 1.6);
    el.style.filter = k >= 1 ? "none" : "blur(" + ((1 - e) * 8).toFixed(2) + "px)";
    el.style.transform = "translateY(" + ((1 - e) * (rise || 22)).toFixed(2) + "px)" + (extra || "");
  }
  function words(el, t0, step) {
    $$("#" + el.closest(".sc").id + " .cap .w").forEach(function (w, i) {
      arrive(w, p(window.__t, t0 + i * step, t0 + i * step + .42), 18);
    });
  }

  var SCENES = [
    { id: "s1", a: 0, b: 5 * B, ox: 50, oy: 50 },
    { id: "s2", a: 5 * B, b: 9 * B, ox: 50, oy: 62 },
    { id: "s3", a: 9 * B, b: 15 * B, ox: 50, oy: 36 },
    { id: "s4", a: 15 * B, b: 22 * B, ox: 50, oy: 8 },
    { id: "s5", a: 22 * B, b: 27 * B, ox: 50, oy: 52 },
    { id: "s6", a: 27 * B, b: 32 * B, ox: 50, oy: 50 }
  ];
  var WIPE = 0.42;

  function render(t) {
    window.__t = t;
    // Scene visibility and the circular wipe that brings each one in.
    SCENES.forEach(function (s, i) {
      var el = document.getElementById(s.id);
      var next = SCENES[i + 1];
      var on = t >= s.a - 0.06 && (!next || t < next.a + WIPE);
      el.style.display = on ? "block" : "none";
      el.style.zIndex = i + 1;
      if (i === 0) { el.style.clipPath = "none"; return; }
      var k = inout(p(t, s.a - 0.06, s.a + WIPE));
      el.style.clipPath = k >= 1 ? "none" : "circle(" + (k * 125).toFixed(2) + "% at " + s.ox + "% " + s.oy + "%)";
    });
    var u;

    // 1. Hook
    u = t;
    var hk = p(u, 0.02, 0.34);
    var e = out3(hk);
    var hook = $(".hook");
    hook.style.opacity = hk > 0 ? 1 : 0;
    hook.style.transform = "scale(" + (1.18 - .18 * e).toFixed(4) + ")";
    hook.style.filter = hk >= 1 ? "none" : "blur(" + ((1 - e) * 10).toFixed(2) + "px)";
    var fl = back(p(u, 0.42, 0.7));
    $(".hk-flag").style.transform = "scale(" + fl.toFixed(4) + ")";
    $(".hk-flag").style.opacity = p(u, 0.42, 0.5);
    $(".ghost").style.transform = "translateY(" + (-u * 14).toFixed(2) + "px)";
    words($("#q"), 0.85, 0.16);
    // the number leans back as the question lands
    var lean = out3(p(u, 2.3, 3.1));
    hook.style.transform += " translateY(" + (-lean * 16).toFixed(2) + "px)";

    // 2. Reveal
    u = t - SCENES[1].a;
    var ic = p(u, 0.06, 0.5);
    $("#s2 .icon").style.transform = "scale(" + (0.55 + 0.45 * back(ic)).toFixed(4) + ")";
    $("#s2 .icon").style.opacity = clamp(ic * 2);
    var hl = out3(p(u, 0.06, 1.4));
    $("#s2 .halo").style.transform = "scale(" + (0.4 + 0.75 * hl).toFixed(4) + ")";
    $("#s2 .halo").style.opacity = (0.2 + 0.8 * hl).toFixed(3);
    arrive($("#s2 .name"), p(u, 0.22, 0.7), 26);
    arrive($("#s2 .sub"), p(u, 0.46, 0.9), 16);

    // 3. The sheet is read
    u = t - SCENES[2].a;
    words($("#s3 .cap"), 0.12, 0.12);
    var al = inout(p(u, 0.15, 0.95));
    $("#s3 .sheet").style.transform = "rotateX(" + (26 * (1 - al)).toFixed(3) + "deg) rotate(" + (side * -5 * (1 - al)).toFixed(3) + "deg) scale(" + (.9 + .1 * al).toFixed(4) + ")";
    $("#s3 .frame").style.opacity = (.2 + .8 * al).toFixed(3);
    $("#s3 .frame").style.transform = "scale(" + (1.08 - .08 * al).toFixed(4) + ")";
    var rows = $$("#s3 .row");
    var first = rows[0].offsetTop, last = rows[rows.length - 1].offsetTop + rows[rows.length - 1].offsetHeight;
    var b0 = 1.0, b1 = 3.25;
    var bk = p(u, b0, b1);
    var beam = $("#s3 .beam");
    beam.style.opacity = u > b0 - .1 && u < b1 + .2 ? Math.min(p(u, b0 - .1, b0), 1 - p(u, b1, b1 + .2)) : 0;
    beam.style.transform = "translateY(" + (first + (last - first) * inout(bk)).toFixed(2) + "px)";
    rows.forEach(function (r, i) {
      var y = r.offsetTop + r.offsetHeight * .45;
      // when the beam crosses this row, in seconds
      var cross = b0 + (b1 - b0) * invInout((y - first) / (last - first));
      var k = p(u, cross, cross + .32);
      r.style.setProperty("--hl", k.toFixed(3));
      var ann = r.querySelector(".ann");
      ann.style.opacity = k.toFixed(3);
      ann.style.transform = "translateX(" + ((1 - out3(k)) * 14 * (RTL ? 1 : -1)).toFixed(2) + "px)";
    });
    arrive($("#s3 .illus"), p(u, 3.3, 3.6), 8);

    // 4. A dose, on time
    u = t - SCENES[3].a;
    words($("#s4 .cap"), 0.1, 0.12);
    var ph = out3(p(u, 0.05, 0.85));
    $("#p4").style.transform = "translateY(" + ((1 - ph) * 520).toFixed(2) + "px) rotate(" + (side * -3 * ph).toFixed(3) + "deg)";
    var nt = p(u, 0.62, 1.0);
    var note = $("#n4");
    note.style.opacity = clamp(nt * 2);
    note.style.transform = "translateY(" + ((1 - back(nt)) * -46).toFixed(2) + "px) scale(" + (.96 + .04 * out3(nt)).toFixed(4) + ")";
    var tap = 2.45;
    var btn = $("#n4 button");
    var press = p(u, tap - .12, tap) * (1 - p(u, tap + .02, tap + .16));
    btn.style.transform = "scale(" + (1 - .05 * press).toFixed(4) + ")";
    var sw = p(u, tap + .14, tap + .42);
    $("#n4 .note-a").style.opacity = (1 - sw).toFixed(3);
    $("#n4 .note-b").style.opacity = sw.toFixed(3);
    $("#n4 .note-b").style.transform = "translateY(" + ((1 - out3(sw)) * 10).toFixed(2) + "px)";
    $("#n4 .tick").style.transform = "scale(" + back(p(u, tap + .2, tap + .5)).toFixed(4) + ")";
    // the note shrinks to the confirmed state
    var h0 = $("#n4 .note-a").offsetHeight + 52, h1 = 52 + $("#n4 .note-b").offsetHeight;
    note.style.height = (h0 + (h1 - h0) * inout(sw) + 26).toFixed(1) + "px";
    var rp = p(u, tap - .06, tap + .5);
    var rip = $("#n4 .ripple");
    rip.style.left = (btn.offsetLeft + btn.offsetWidth * (RTL ? .38 : .62)) + "px";
    rip.style.top = (btn.offsetTop + btn.offsetHeight * .55) + "px";
    rip.style.opacity = rp > 0 && rp < 1 ? (1 - rp).toFixed(3) : 0;
    rip.style.transform = "scale(" + (0.4 + 7 * out3(rp)).toFixed(3) + ")";
    var st = p(u, 3.05, 3.4);
    $("#streak").style.opacity = clamp(st * 2);
    $("#streak").style.transform = "translateX(-50%) translateY(" + (330 + h1 + 26 + 24 - 560 + (1 - out3(st)) * 18).toFixed(1) + "px) scale(" + (.9 + .1 * back(st)).toFixed(4) + ")";

    // 5. The family
    u = t - SCENES[4].a;
    words($("#s5 .cap"), 0.1, 0.14);
    var fa = out3(p(u, 0.05, 0.8));
    var fb = out3(p(u, 0.18, 0.95));
    $("#p5a").style.transform = "translateX(" + (side * (-60 - (1 - fa) * 380)).toFixed(2) + "px) rotate(" + (side * -4 * fa).toFixed(3) + "deg)";
    $("#p5b").style.transform = "translateX(" + (side * (80 + (1 - fb) * 380)).toFixed(2) + "px) rotate(" + (side * 7 * fb).toFixed(3) + "deg)";
    var bb = p(u, 1.0, 1.36);
    $("#b5").style.opacity = clamp(bb * 2);
    $("#b5").style.transform = "translateY(" + ((1 - out3(bb)) * 24).toFixed(2) + "px) scale(" + (.94 + .06 * back(bb)).toFixed(4) + ")";

    // 6. Outro
    u = t - SCENES[5].a;
    var oi = p(u, 0.06, 0.48);
    $("#s6 .icon").style.transform = "scale(" + (0.55 + 0.45 * back(oi)).toFixed(4) + ")";
    $("#s6 .icon").style.opacity = clamp(oi * 2);
    arrive($("#s6 .name"), p(u, 0.2, 0.62), 24);
    arrive($("#s6 .sub"), p(u, 0.38, 0.8), 14);
    arrive($(".stores"), p(u, 0.56, 0.98), 14);
    arrive($(".url"), p(u, 0.7, 1.1), 10);
  }

  // inverse of inout() on [0,1], so annotations fire exactly when the beam passes
  function invInout(y) {
    y = clamp(y);
    var lo = 0, hi = 1;
    for (var i = 0; i < 30; i++) { var m = (lo + hi) / 2; if (inout(m) < y) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }

  window.render = render;
  window.FILM = { duration: DURATION, beat: B, scenes: SCENES, lang: LANG };
  var q = new URLSearchParams(location.search).get("t");
  render(q ? parseFloat(q) : 0);
})();
