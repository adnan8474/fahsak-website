#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The iLight product page, /ilight/ and /en/ilight/.   Run: python build_ilight.py

Rules for this page (Adnan, 28 Dec 2026): the product is called iLight only, no
maker or importer name, no price, and the only way to buy is to contact us.
Claims stay at "reduces hair growth gradually": never permanent, never painless,
never a number of weeks (the booklet in the box has the schedule).
The health answers in the suitability check never leave the browser; the
WhatsApp text carries the model, the city and the outcome only.
"""
import json
import os

import build_tools as bt
from build_chrome import footer as chrome_footer, load_articles, headline

BASE, SITE, e = bt.BASE, "https://www.sihtak.com", bt.e
WA = "447440487115"
IG = "https://instagram.com/sihtak_app"
IMG = "/images/ilight/"
MORE = ["home-laser-hair-removal-guide", "laser-hair-removal-sessions", "ipl-vs-laser-difference",
        "ingrown-hairs-guide", "shaving-waxing-sugaring-compared", "laser-hair-removal-pregnancy"]

T = {
"ar": dict(
  title="iLight ليزر منزلي لإزالة الشعر بالضوء النبضي", other="EN",
  desc="iLight ليزر منزلي بالضوء النبضي يخفف نمو الشعر تدريجياً. شاهدي الفيلم، وتحققي من ملاءمته لبشرتك وشعرك، وقارني Classic و Deluxe، وراسلينا لمعرفة السعر.",
  h1="ليزر منزلي لتخفيف نمو الشعر",
  sub="ومضات ضوئية على بشرة محلوقة وجافة، في بيتك وفي الوقت الذي يناسبك. يخفّ نموّ الشعر تدريجياً مع تكرار الجلسات.",
  ask="اسألي عن السعر على واتساب", check="هل يناسبني؟", press="المسي نافذة الضوء",
  film_h="شاهدي iLight", film_p="دقيقة واحدة: من فتح العلبة إلى الومضة.", film_l="شغّلي الصوت",
  how_h="كيف يعمل الضوء", how_p="تمتص صبغة الشعرة الداكنة ومضة الضوء فتتحول إلى حرارة عند الجذر، فيتباطأ نموها. اختاري لون الشعر ثم أطلقي ومضة لتري الفرق.",
  hair=["أسود", "بني", "أشقر فاتح", "أحمر", "أبيض"], fire="أطلقي ومضة", hair_l="لون الشعر",
  good="الصبغة الداكنة تمتص الضوء، فتصل الحرارة إلى الجذر.", bad="صبغة هذا الشعر قليلة، فلا يمتص ما يكفي من الضوء. لا ننصحك بالجهاز.",
  done="مع تكرار الجلسات يخفّ الشعر وتبدو المسام أضيق.",
  idle="اختاري لوناً ثم اضغطي الزر، وكرّري الومضة.", sess="مع تكرار الجلسات", s0="البداية", s1="بعد جلسات متكررة", sess_n="رسم توضيحي للفكرة، ولا يمثل نتيجة مقاسة. تختلف النتائج من شخص إلى آخر.",
  skin_alt="رسم لمقطع في الجلد يصل فيه الضوء من الجهاز إلى جذر الشعرة",
  cmp_h="Classic أو Deluxe", cmp_p="كلاهما بعدد الومضات نفسه وبخمسة مستويات. Deluxe أعلى طاقة بقليل، وله شاشة.",
  c_sub="مؤشرات ضوئية تبيّن مستوى الطاقة.", d_sub="شاشة تعرض عدد الومضات ومستوى الطاقة.",
  spec=[("300,000", "ومضة"), ("5", "مستويات للطاقة")], jl="جول بالومضة", pick="اسألي عن {}", screen_alt="شاشة iLight Deluxe تعرض عدد الومضات ومستوى الطاقة",
  chk_h="هل يناسبك الجهاز؟", chk_p="ثلاثة أسئلة قبل أن تطلبي. إجاباتك تبقى في هذه الصفحة، ونص الرسالة يذكر النتيجة فقط.",
  q1="ما لون بشرتك؟", skin=["بيضاء", "عاجية", "بيج", "حنطية فاتحة", "حنطية غامقة", "داكنة جداً"], q2="ما لون الشعر في المنطقة المطلوبة؟",
  q3="هل ينطبق عليك أي مما يلي؟", none="لا شيء مما سبق",
  cond=["عمري أقل من 18 عاماً", "حامل أو مرضع", "صرع، أو نوبات تثيرها الأضواء الوامضة", "دواء يزيد الحساسية للضوء، مثل الإيزوتريتينوين", "مرض يزيد الحساسية للضوء، مثل الذئبة، أو ميل إلى الجدرات", "سمرة حديثة أو حرق شمس، أو جرح أو التهاب في المنطقة"],
  wait="أجيبي عن الأسئلة الثلاثة لتظهر النتيجة.",
  v_yes=("يمكنك تجربته", "ابدئي بأدنى مستوى، واختبري منطقة صغيرة أولاً كما في دليل الاستخدام."),
  v_care=("بحذر", "بشرتك تمتص ضوءاً أكثر. استشيري طبيب الجلدية قبل الشراء، ثم ابدئي بأدنى مستوى بعد اختبار منطقة صغيرة."),
  v_hair=("لا ننصحك به", "الضوء لا يؤثر جيداً في الشعر الأشقر الفاتح أو الأحمر أو الأبيض."),
  v_skin=("لا يناسبك", "البشرة الداكنة جداً تمتص الضوء وقد تتعرض للحروق أو التصبغ. اسألي طبيب الجلدية عن ليزر مناسب لبشرتك."),
  v_cond=("لا تستخدميه الآن", "هناك سبب يمنع الاستخدام أو يستدعي سؤال الطبيب أولاً."),
  model="الطراز", city="المدينة", city_ph="مثال: دمشق", either="لم أقرر بعد", send="راسلينا على واتساب",
  step_h="طريقة الاستخدام", steps=[("shave", "احلقي", "بلا شمع أو ملقط، فالضوء يحتاج إلى الجذر."), ("dry", "جففي", "بشرة نظيفة وجافة، بلا كريمات أو عطور."), ("level", "اختاري المستوى", "ابدئي بالأدنى، واختبري منطقة صغيرة."), ("flash", "أطلقي الومضة", "ثبتي النافذة على الجلد، ثم انتقلي إلى الموضع المجاور.")],
  step_n="ارتدي النظارة، ولا تنظري إلى الومضة. مواعيد الجلسات في الدليل المرفق مع جهازك.",
  box_h="محتويات العلبة", box_p="اضغطي على النقاط.", box_alt="علبة iLight مع الجهاز والنظارة والحقيبة",
  box=[(74, 73, "الجهاز", "مع كابل الطاقة"), (38, 91, "نظارة", "ارتديها أثناء كل جلسة"), (62, 84, "حقيبة قماشية", "لحفظ الجهاز"), (20, 40, "العلبة", "وفيها دليل الاستخدام")],
  faq_h="أسئلة شائعة", faqs=[
   ("هل يزيل iLight الشعر نهائياً؟", "لا. يخفف نمو الشعر تدريجياً، وتحتاجين إلى جلسات متابعة للحفاظ على النتيجة."),
   ("متى تظهر النتيجة؟", "لا تظهر من جلسة واحدة. تأتي تدريجياً مع الالتزام بمواعيد الدليل، وتختلف من شخص إلى آخر."),
   ("هل يؤلم؟", "قد تشعرين بحرارة أو وخز خفيف. اخفضي المستوى إن أزعجك، وتوقفي إن شعرت بألم."),
   ("هل iLight ليزر؟", "يُعرف هذا النوع باسم الليزر المنزلي، لكنه يعمل بالضوء النبضي IPL، وهو ضوء واسع الطيف وليس شعاع ليزر."),
   ("أين لا أستخدمه؟", "حول العينين، وعلى الشفتين والرقبة والحلمتين والأعضاء التناسلية، وفوق الوشوم والشامات والبقع الداكنة."),
   ("متى أتوقف وأستشير الطبيب؟", "عند ظهور حروق أو بثور أو تورم، أو تغيّر مستمر في لون الجلد."),
   ("كيف أطلبه؟", "راسلينا على واتساب أو إنستغرام. نجيبك بالسعر والتوفر والتوصيل، ولا يوجد دفع عبر الموقع.")],
  buy_h="للسعر والتوصيل", buy_p="راسلينا بالطراز والمدينة، ونجيبك بالسعر والتوفر وموعد التوصيل.", ig="راسلينا على إنستغرام",
  note="iLight جهاز عناية شخصية للاستخدام المنزلي، وليس جهازاً طبياً. اقرئي دليل الاستخدام كاملاً قبل الجلسة الأولى.",
  more_h="مقالات عن إزالة الشعر", more_n="مقالات صحتك للتثقيف، ولا تروّج لجهاز بعينه.",
  msg="مرحباً، أود معرفة سعر جهاز iLight.", m_model="الطراز", m_city="المدينة", m_fit={"yes": "أكملت أسئلة الملاءمة: مناسب", "care": "أكملت أسئلة الملاءمة: بحذر"}, home="الرئيسية"),
"en": dict(
  title="iLight home hair removal device with pulsed light (IPL)", other="عربي",
  desc="iLight is a home device that gradually reduces hair growth with pulsed light. Watch the film, check it suits your skin and hair, compare Classic and Deluxe, and message us for the price.",
  h1="A home device that reduces hair growth with light",
  sub="Flashes of light on shaved, dry skin, at home and at a time that suits you. Hair growth slows gradually as you repeat the sessions.",
  ask="Ask for the price on WhatsApp", check="Does it suit me?", press="Touch the light window",
  film_h="See iLight", film_p="One minute, from opening the box to the flash. In Arabic.", film_l="Play with sound",
  how_h="How the light works", how_p="Pigment in dark hair absorbs the flash and turns it into heat at the root, which slows growth. Choose a hair colour, then fire a flash to see the difference.",
  hair=["Black", "Brown", "Light blonde", "Red", "White"], fire="Fire a flash", hair_l="Hair colour",
  good="Dark pigment absorbs the light, so the heat reaches the root.", bad="This hair has little pigment, so it does not absorb enough light. We do not recommend the device.",
  done="As sessions repeat, there is less hair and pores look smaller.",
  idle="Choose a colour, press the button, then flash again.", sess="As sessions repeat", s0="At the start", s1="After repeated sessions", sess_n="An illustration of the idea, not a measured result. Results differ from person to person.",
  skin_alt="Drawing of a section of skin with light from the device reaching the hair root",
  cmp_h="Classic or Deluxe", cmp_p="Both have the same number of flashes and five levels. Deluxe gives slightly more energy and has a screen.",
  c_sub="Indicator lights show the energy level.", d_sub="A screen shows the flash count and the energy level.",
  spec=[("300,000", "flashes"), ("5", "energy levels")], jl="joules a flash", pick="Ask about {}", screen_alt="The iLight Deluxe screen showing the flash count and energy level",
  chk_h="Does the device suit you?", chk_p="Three questions before you order. Your answers stay on this page. The message only mentions the result.",
  q1="What is your skin tone?", skin=["White", "Ivory", "Beige", "Light brown", "Medium brown", "Very dark"], q2="What colour is the hair you want to treat?",
  q3="Do any of these apply to you?", none="None of these",
  cond=["I am under 18", "Pregnant or breastfeeding", "Epilepsy, or seizures triggered by flashing lights", "A medicine that increases light sensitivity, such as isotretinoin", "A condition that increases light sensitivity, such as lupus, or a tendency to keloids", "A recent tan or sunburn, or a wound or infection in the area"],
  wait="Answer the three questions to see the result.",
  v_yes=("You can try it", "Start on the lowest level and test a small area first, as the booklet explains."),
  v_care=("With caution", "Your skin absorbs more light. Ask a dermatologist before you buy, then start on the lowest level after testing a small area."),
  v_hair=("We do not recommend it", "The light has little effect on light blonde, red or white hair."),
  v_skin=("Not suitable", "Very dark skin absorbs the light and could burn or change colour. Ask a dermatologist about a laser that suits your skin."),
  v_cond=("Do not use it now", "There is a reason not to use it, or to ask a doctor first."),
  model="Model", city="City", city_ph="For example: Damascus", either="Not decided yet", send="Message us on WhatsApp",
  step_h="How to use it", steps=[("shave", "Shave", "No waxing or plucking, because the light needs the root."), ("dry", "Dry", "Clean, dry skin with no cream or perfume."), ("level", "Choose a level", "Start on the lowest and test a small area."), ("flash", "Flash", "Hold the window flat on the skin, then move to the next spot.")],
  step_n="Wear the glasses and do not look at the flash. The session schedule is in the booklet with your device.",
  box_h="What is in the box", box_p="Press the dots.", box_alt="The iLight box with the device, glasses and pouch",
  box=[(74, 73, "The device", "with its power cable"), (38, 91, "Glasses", "wear them in every session"), (62, 84, "Fabric pouch", "to store the device"), (20, 40, "The box", "with the instruction booklet")],
  faq_h="Questions", faqs=[
   ("Does iLight remove hair permanently?", "No. It reduces hair growth gradually, and you need follow-up sessions to keep the result."),
   ("When will I see a result?", "Not after one session. It comes gradually if you keep to the schedule in the booklet, and it differs from person to person."),
   ("Does it hurt?", "You may feel warmth or a light sting. Lower the level if it bothers you, and stop if it hurts."),
   ("Is iLight a laser?", "No. It uses intense pulsed light (IPL), which covers a broad range of colours. Many people call home devices lasers, although most work this way."),
   ("Where should I not use it?", "Around the eyes, on the lips, neck, nipples or genitals, or over tattoos, moles and dark spots."),
   ("When should I stop and see a doctor?", "If you get burns, blisters, swelling or a lasting change in skin colour."),
   ("How do I order?", "Message us on WhatsApp or Instagram. We reply with the price, availability and delivery. There is no payment on this website.")],
  buy_h="Price and delivery", buy_p="Send us the model and your city, and we will reply with the price, availability and delivery date.", ig="Message us on Instagram",
  note="iLight is a personal care device for home use, not a medical device. Read the whole booklet before your first session.",
  more_h="Articles about hair removal", more_n="Sihtak articles are for education and do not promote any device.",
  msg="Hello, I would like to know the price of iLight.", m_model="Model", m_city="City", m_fit={"yes": "I completed the suitability questions: suitable", "care": "I completed the suitability questions: with caution"}, home="Home"),
}

HAIR = ["#1E1714", "#5A3A24", "#E3CC8E", "#C4591F", "#D9DBDD"]
SKIN = ["#FBE9DD", "#F5D9BF", "#EABF9C", "#CF9468", "#9C6242", "#583425"]
WA_SVG = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.200zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.300-.4.700-1.300.1-.2 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.900 2.900 0 0 0-.9 2.200 5 5 0 0 0 1.100 2.700 11.500 11.500 0 0 0 4.400 3.900c1.600.7 2.300.8 3.100.6a2.600 2.600 0 0 0 1.700-1.200 2.100 2.100 0 0 0 .2-1.200c-.1-.1-.3-.2-.5-.3z"/></svg>'

PAGE_V = "2026122803"


def head(lang, t):
    ar, en = f"{SITE}/ilight/", f"{SITE}/en/ilight/"
    url = ar if lang == "ar" else en
    o = bt.L[lang]
    j = lambda d: json.dumps(d, ensure_ascii=False)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]]}
    vid = {"@context": "https://schema.org", "@type": "VideoObject", "name": t["film_h"], "description": t["desc"], "thumbnailUrl": f"{SITE}{IMG}film-poster.jpg",
           "contentUrl": f"{SITE}{IMG}film.mp4", "uploadDate": "2026-12-28T12:00:00+03:00", "duration": "PT66S", "inLanguage": "ar"}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home"], "item": f"{SITE}/" if lang == "ar" else f"{SITE}/en/"}, {"@type": "ListItem", "position": 2, "name": "iLight", "item": url}]}
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}" data-theme="light">
<head>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-JGTTBKMM4G"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-JGTTBKMM4G');
  </script>
  <script src="/analytics.js" defer></script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(t['title'])} | {o['site']}</title>
  <meta name="description" content="{e(t['desc'], True)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="ar" href="{ar}">
  <link rel="alternate" hreflang="en" href="{en}">
  <link rel="alternate" hreflang="x-default" href="{ar}">
  <meta property="og:title" content="{e(t['title'], True)}">
  <meta property="og:description" content="{e(t['desc'], True)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}{IMG}share-{lang}.jpg">
  <meta property="og:site_name" content="Sihtak">
  <meta property="og:locale" content="{o['oglocale']}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="manifest" href="/manifest.json">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" type="image/png" href="/icon.png">
  <link rel="apple-touch-icon" href="/icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@500;600;700&family=Tajawal:wght@400;500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css?v={bt.ASSET_V}">
  <link rel="stylesheet" href="/ilight.css?v={PAGE_V}">
  <script type="application/ld+json">{j(faq)}</script>
  <script type="application/ld+json">{j(vid)}</script>
  <script type="application/ld+json">{j(crumb)}</script>
</head>
"""


def wa_btn(t, label, where, model="", cls="il-btn"):
    from urllib.parse import quote
    msg = t["msg"] + (f"\n{t['m_model']}: iLight {model}" if model else "")
    return (f'<a class="{cls}" href="https://wa.me/{WA}?text={quote(msg)}" target="_blank" rel="noopener" data-wa="{where}">{WA_SVG}<span>{e(label)}</span></a>')


def page(lang, articles):
    t = T[lang]
    ar = lang == "ar"
    o = bt.L[lang]
    pre = "" if ar else "/en"
    sw = lambda name, cols, labels: "".join(
        f'<label class="il-sw"><input type="radio" name="{name}" value="{i}"><i style="--c:{c}"></i><span>{e(l)}</span></label>' for i, (c, l) in enumerate(zip(cols, labels)))
    specs = "".join(f"<li><b>{n}</b> {e(l)}</li>" for n, l in t["spec"])
    by = {a["slug"]: a for a in articles}
    more = "".join(f'<li><a href="{pre}/articles/{s}/">{e(headline(by[s], lang))}</a></li>' for s in MORE if s in by)
    data = dict(done=t["done"], good=t["good"], bad=t["bad"], idle=t["idle"], wait=t["wait"], yes=t["v_yes"], care=t["v_care"], hair=t["v_hair"], skin=t["v_skin"], cond=t["v_cond"],
                msg=t["msg"], mModel=t["m_model"], mCity=t["m_city"], fit=t["m_fit"], wa=WA)
    device = lambda k, w, h, alt, extra="": f'<img src="{IMG}{k}.webp" width="{w}" height="{h}" alt="{e(alt, True)}"{extra}>'
    H = [head(lang, t), f"""<body class="il">
  <nav class="nav" aria-label="Main navigation"><div class="nav-inner">
    <a href="{pre}/" class="nav-brand" aria-label="Sihtak"><img src="/images/app-icon-112.webp" alt="" class="nav-logo" width="36" height="36"><span class="nav-name">{o['site']}</span></a>
    <div class="nav-actions"><a href="{o['articles_href']}" class="il-nav">{o['articles_label']}</a><a class="lang-btn" href="{'/en/ilight/' if ar else '/ilight/'}">{t['other']}</a></div>
  </div></nav>
  <main>
    <header class="il-hero" id="top">
      <div class="il-hero-copy">
        <p class="il-name" dir="ltr">iLight</p>
        <h1>{e(t['h1'])}</h1>
        <p class="il-sub">{e(t['sub'])}</p>
        <div class="il-row">{wa_btn(t, t['ask'], 'hero')}<a class="il-link" href="#check">{e(t['check'])}</a></div>
      </div>
      <div class="il-stage">
        {device('deluxe', 588, 981, 'iLight Deluxe', ' class="il-dev il-dev-d" fetchpriority="high"')}
        {device('classic', 560, 1090, 'iLight Classic', ' class="il-dev il-dev-c" fetchpriority="high"')}
        <button type="button" class="il-window" aria-label="{e(t['press'], True)}"></button>
        <span class="il-hint">{e(t['press'])}</span>
      </div>
      <div class="il-burst" aria-hidden="true"></div>
    </header>

    <section class="il-film il-wrap">
      <div><h2>{e(t['film_h'])}</h2><p>{e(t['film_p'])}</p></div>
      <div class="il-player"><video src="{IMG}film.mp4" poster="{IMG}film-poster.jpg" width="720" height="1280" preload="none" playsinline controls></video><button type="button" class="il-sound" hidden><span>{e(t['film_l'])}</span></button></div>
    </section>

    <section class="il-how" id="how"><div class="il-wrap il-how-in">
      <div class="il-lab">
        <svg id="skin" preserveAspectRatio="xMidYMid slice" viewBox="0 0 640 520" role="img" aria-label="{e(t['skin_alt'], True)}"></svg>
      </div>
      <div class="il-how-copy">
        <h2>{e(t['how_h'])}</h2><p>{e(t['how_p'])}</p>
        <fieldset><legend>{e(t['hair_l'])}</legend><div class="il-sws">{sw('demo', HAIR, t['hair'])}</div></fieldset>
        <button type="button" class="il-btn il-btn-dark" id="fire">{e(t['fire'])}</button>
        <p class="il-say" id="say" aria-live="polite">{e(t['idle'])}</p>
        <label class="il-range"><span>{e(t['sess'])}</span><input type="range" id="sess" min="0" max="4" value="0" step="1"><span class="il-ends"><small>{e(t['s0'])}</small><small>{e(t['s1'])}</small></span></label>
        <p class="il-small">{e(t['sess_n'])}</p>
      </div>
      <img class="il-skin" src="{IMG}skin.webp" width="1000" height="1000" loading="lazy" alt="{e(t['skin_alt'], True)}">
    </div></section>

    <section class="il-cmp" data-m="deluxe"><div class="il-wrap">
      <h2>{e(t['cmp_h'])}</h2><p>{e(t['cmp_p'])}</p>
      <div class="il-tabs" role="group"><button type="button" data-m="classic" aria-pressed="false" dir="ltr">Classic</button><button type="button" data-m="deluxe" aria-pressed="true" dir="ltr">Deluxe</button></div>
      <div class="il-models">
        <article data-m="classic"><div class="il-pic">{device('classic', 560, 1090, 'iLight Classic', ' loading="lazy"')}</div><h3 dir="ltr">iLight Classic</h3><p>{e(t['c_sub'])}</p><ul>{specs}<li><b>19</b> {e(t['jl'])}</li></ul>{wa_btn(t, t['pick'].format('Classic'), 'classic', 'Classic')}</article>
        <article data-m="deluxe"><div class="il-pic">{device('deluxe', 588, 981, 'iLight Deluxe', ' loading="lazy"')}</div><h3 dir="ltr">iLight Deluxe</h3><p>{e(t['d_sub'])}</p><ul>{specs}<li><b>21.7</b> {e(t['jl'])}</li></ul>{wa_btn(t, t['pick'].format('Deluxe'), 'deluxe', 'Deluxe')}</article>
      </div>
      <img class="il-screen" src="{IMG}deluxe-screen.webp" width="1200" height="698" loading="lazy" alt="{e(t['screen_alt'], True)}">
    </div></section>

    <section class="il-check" id="check"><div class="il-wrap">
      <h2>{e(t['chk_h'])}</h2><p>{e(t['chk_p'])}</p>
      <form id="fit" onsubmit="return false">
        <fieldset><legend>{e(t['q1'])}</legend><div class="il-sws">{sw('skin', SKIN, t['skin'])}</div></fieldset>
        <fieldset><legend>{e(t['q2'])}</legend><div class="il-sws">{sw('hair', HAIR, t['hair'])}</div></fieldset>
        <fieldset><legend>{e(t['q3'])}</legend><div class="il-conds">{''.join(f'<label><input type="checkbox" name="cond" value="{i}"><span>{e(c)}</span></label>' for i, c in enumerate(t['cond']))}<label><input type="checkbox" id="none"><span>{e(t['none'])}</span></label></div></fieldset>
        <div class="il-verdict" id="verdict" aria-live="polite"><p>{e(t['wait'])}</p></div>
        <div class="il-order" id="order" hidden>
          <label>{e(t['model'])}<select id="model"><option value="">{e(t['either'])}</option><option>Classic</option><option>Deluxe</option></select></label>
          <label>{e(t['city'])}<input id="city" type="text" maxlength="40" autocomplete="off" placeholder="{e(t['city_ph'], True)}"></label>
          <a class="il-btn" id="order-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" data-wa="check">{WA_SVG}<span>{e(t['send'])}</span></a>
        </div>
      </form>
    </div></section>

    <section class="il-steps il-wrap">
      <h2>{e(t['step_h'])}</h2>
      <ol>{''.join(f'<li><video src="{IMG}step-{k}.mp4" poster="{IMG}step-{k}.jpg" width="640" height="800" muted loop playsinline preload="none" aria-hidden="true"></video><h3>{e(a)}</h3><p>{e(b)}</p></li>' for k, a, b in t['steps'])}</ol>
      <p class="il-small">{e(t['step_n'])}</p>
    </section>

    <section class="il-box"><div class="il-wrap">
      <h2>{e(t['box_h'])}</h2><p>{e(t['box_p'])}</p>
      <div class="il-boxpic">{device('box', 1300, 763, t['box_alt'], ' loading="lazy"')}{''.join(f'<button type="button" style="left:{x}%;top:{y}%" aria-label="{e(a, True)}" data-a="{e(a, True)}" data-b="{e(b, True)}"></button>' for x, y, a, b in t['box'])}</div>
      <p class="il-boxsay" aria-live="polite"><b>{e(t['box'][0][2])}</b> {e(t['box'][0][3])}</p>
    </div></section>

    <section class="il-faq il-wrap"><h2>{e(t['faq_h'])}</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faqs'])}</section>

    <section class="il-buy"><div class="il-wrap"><h2>{e(t['buy_h'])}</h2><p>{e(t['buy_p'])}</p>
      <div class="il-row">{wa_btn(t, t['send'], 'end')}<a class="il-link" href="{IG}" target="_blank" rel="noopener" data-wa="instagram">{e(t['ig'])}</a></div>
      <p class="il-small">{e(t['note'])}</p></div></section>
""", (f'    <section class="il-more il-wrap"><h2>{e(t["more_h"])}</h2><ul>{more}</ul><p class="il-small">{e(t["more_n"])}</p></section>\n' if more else ""),
    f"""  </main>
  <div class="il-bar">{wa_btn(t, t['ask'], 'bar')}</div>
{chrome_footer(lang, credit=False)}
  <script>window.IL={json.dumps(data, ensure_ascii=False)};</script>
  <script src="/ilight.js?v={PAGE_V}"></script>
</body>
</html>
"""]
    return "".join(H)


def main():
    arts = load_articles()
    for lang in ("ar", "en"):
        d = os.path.join(BASE, "ilight") if lang == "ar" else os.path.join(BASE, "en", "ilight")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page(lang, arts))
        print("  ilight", lang)


if __name__ == "__main__":
    main()
