#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""App landing pages: one indexable page per thing people search for when they
want an app, not an article. Search Console (Nov/Dec 2026) shows the homepage
ranking for "برنامج قراءة التحاليل الطبية مجاناً" and "تطبيق صحتك" with nothing
built for those queries. Each page: the problem in plain words, what the app
does about it, real screenshots, three install steps, honest limits, FAQ.

Writes /<slug>/ and /en/<slug>/ plus images/landing/qr-app.png.
Store buttons go through /app/?src=lp-<slug>, which records the source and
sends a phone straight to its store.   Run:  python build_landing.py
"""
import json
import os

import build_tools as bt
from build_chrome import serp_title, serp_desc, footer as chrome_footer

BASE = bt.BASE
SITE = "https://www.sihtak.com"
e = bt.e
PLAY = bt.PLAY
APPSTORE = "https://apps.apple.com/us/app/sihtak-%D8%B5%D8%AD%D8%AA%D9%83/id6764330989"

SHOT_ALT = {
    "ar": {"lab": "شاشة قراءة تقرير التحليل في تطبيق صحتك", "labs": "سجل نتائج التحاليل ومتابعة تغيّرها",
           "chat": "المساعد الصحي يجيب بالعربية", "meds": "قائمة الأدوية والتذكيرات",
           "family": "متابعة صحة أفراد العائلة", "home": "الشاشة الرئيسية لتطبيق صحتك",
           "first": "أول خطوة بعد تثبيت التطبيق"},
    "en": {"lab": "Sihtak reading a lab report", "labs": "Saved lab results and their trend",
           "chat": "The health assistant answering in Arabic", "meds": "Medicines and reminders",
           "family": "Following family members' health", "home": "Sihtak home screen",
           "first": "The first step after installing"},
}

STEPS = {
    "ar": ["افتح الرابط من هاتفك، فيأخذك مباشرة إلى متجر Google Play أو App Store.",
           "اضغط تثبيت. التطبيق مجاني ولا يطلب بطاقة دفع.",
           "سجّل برقم هاتفك أو بريدك، واختر أول ما تريد فعله: تحليل، أو دواء، أو سؤال."],
    "en": ["Open the link on your phone and it takes you straight to Google Play or the App Store.",
           "Tap install. The app is free and asks for no card.",
           "Sign up with your phone or email, then pick your first step: a lab report, a medicine or a question."],
}

PAGES = [
 {"slug": "lab-test-reader", "shots": ["lab", "labs", "chat"],
  "ar": {
   "title": "برنامج قراءة التحاليل الطبية مجاناً بالعربية",
   "desc": "صوّر تقرير تحليلك واقرأ نتيجته بالعربية في دقيقة: ما معنى كل رقم، وأيها خارج المعدل، وكيف تغيّر منذ آخر مرة. تطبيق صحتك مجاني على أندرويد وآيفون.",
   "keywords": "برنامج قراءة التحاليل الطبية مجانا, تطبيق قراءة التحاليل, موقع قراءة التحاليل الطبية, قراءة نتيجة التحليل بالعربي, شرح التحاليل الطبية, تطبيق صحتك",
   "h1": "اقرأ تحاليلك الطبية بالعربية، مجاناً",
   "sub": "تستلم ورقة مليئة بالاختصارات والأرقام، والطبيب لن تراه قبل أيام. صوّر التقرير، ويشرح لك صحتك كل سطر بلغة بسيطة.",
   "sections": [
    {"h2": "ماذا يفعل صحتك بتقرير التحليل؟", "list": [
      "يقرأ صورة التقرير الورقي أو ملف PDF، ويستخرج اسم كل تحليل ونتيجته ووحدته.",
      "يقارن كل نتيجة بالمعدل المطبوع في تقريرك أنت، ويوضح ما هو داخله وما هو خارجه.",
      "يشرح معنى كل تحليل بجملتين واضحتين: ماذا يقيس، ولماذا قد يرتفع أو ينخفض.",
      "يحفظ النتائج ويرسم تغيّرها مع الوقت، فترى إن كان الحديد أو السكر التراكمي يتحسن.",
      "وإن اختلفت الوحدة بين مختبرين، تحوّلها أدوات التحويل المجانية في موقعنا بين mg/dL و mmol/L."]},
    {"h2": "تحاليل يقرؤها كل يوم", "paras": [
      "صورة الدم الكاملة CBC، والسكر الصائم والتراكمي، والكوليسترول والدهون الثلاثية، ووظائف الكلى والكبد، والغدة الدرقية TSH، وفيتامين د وB12، والفيريتين، وتحليل البول، وهرمون الحمل وغيرها.",
      "ولكل تحليل منها مقالة مفصّلة في مكتبة صحتك، كتبت بالعربية واستندت إلى مصادر علمية منشورة."]},
    {"h2": "ما الذي لا يفعله", "paras": [
      "صحتك أداة للفهم والمتابعة، لا للتشخيص. لا يصف دواءً ولا يقرر علاجاً، وأي نتيجة تقلقك مكانها عند طبيبك. ويخبرك التطبيق بوضوح متى تكون النتيجة سبباً لمراجعة الطبيب سريعاً."]},
   ],
   "faqs": [
    {"q": "هل برنامج قراءة التحاليل في صحتك مجاني فعلاً؟", "a": "نعم. التطبيق مجاني للجميع على أندرويد وآيفون، ولا يطلب بطاقة دفع للتسجيل."},
    {"q": "هل يقرأ التقارير المكتوبة بالإنجليزية؟", "a": "نعم. معظم تقارير المختبرات في المنطقة مكتوبة بالإنجليزية، فيقرؤها التطبيق ويشرحها لك بالعربية."},
    {"q": "هل يغني عن الطبيب؟", "a": "لا. يشرح لك النتيجة لتفهمها وتسأل أسئلة أفضل، لكن التشخيص والعلاج للطبيب الذي يعرف حالتك."},
    {"q": "أين تحفظ صور تقاريري؟", "a": "تحفظ في حسابك فقط، ولا تباع لأي جهة. ويمكنك حذف حسابك وبياناتك كلها من داخل التطبيق متى شئت."}],
  },
  "en": {
   "title": "Free lab test reader app in Arabic and English",
   "desc": "Photograph your lab report and get it explained in a minute: what each number means, which ones are out of range and how they changed. Sihtak is free on Android and iPhone.",
   "keywords": "lab test reader app, read lab results app, blood test results explained app, lab report scanner, Arabic lab results app, Sihtak",
   "h1": "Read your lab results in plain words, free",
   "sub": "You get a sheet of abbreviations and numbers, and the doctor is days away. Take a photo of the report and Sihtak explains every line in plain language.",
   "sections": [
    {"h2": "What Sihtak does with a lab report", "list": [
      "Reads a photo of a paper report or a PDF and pulls out each test, result and unit.",
      "Compares each result with the range printed on your own report and shows what is in and what is out.",
      "Explains each test in two clear sentences: what it measures and why it goes up or down.",
      "Saves results and charts them over time, so you can see whether iron or HbA1c is improving.",
      "If two labs use different units, the free converters on our site switch between mg/dL and mmol/L."]},
    {"h2": "Tests it reads every day", "paras": [
      "Full blood count (CBC), fasting glucose and HbA1c, cholesterol and triglycerides, kidney and liver tests, thyroid TSH, vitamin D and B12, ferritin, urine analysis, pregnancy hCG and more.",
      "Each one has a detailed article in the Sihtak library, written in Arabic and English from published research."]},
    {"h2": "What it does not do", "paras": [
      "Sihtak helps you understand and keep track, it does not diagnose. It does not prescribe or decide treatment, and any result that worries you belongs with your doctor. The app tells you plainly when a result is a reason to see a doctor soon."]},
   ],
   "faqs": [
    {"q": "Is the Sihtak lab reader really free?", "a": "Yes. The app is free for everyone on Android and iPhone and asks for no card to sign up."},
    {"q": "Does it read reports written in English?", "a": "Yes. Most lab reports in the region are in English; the app reads them and explains them in Arabic or English."},
    {"q": "Does it replace my doctor?", "a": "No. It explains the result so you understand it and ask better questions, but diagnosis and treatment are for a doctor who knows you."},
    {"q": "Where are my report photos stored?", "a": "In your account only, and they are never sold. You can delete your account and all your data from inside the app at any time."}],
  }},
 {"slug": "pill-reminder", "shots": ["meds", "home", "chat"],
  "ar": {
   "title": "تطبيق تذكير الدواء مجاناً بالعربية: منبه الأدوية",
   "desc": "منبه أدوية بالعربية يذكّرك بكل جرعة في وقتها، ويسجّل ما أخذته وما فاتك، وينبهك إلى نفاد العلبة. تطبيق صحتك مجاني على أندرويد وآيفون.",
   "keywords": "تطبيق تذكير الدواء, منبه الدواء, برنامج تذكير بمواعيد الدواء, تطبيق منبه الأدوية بالعربي, تذكير الدواء لكبار السن, تطبيق صحتك",
   "h1": "لا تنسَ دواءك بعد اليوم",
   "sub": "ضغط، وسكر، وغدة، وفيتامينات، ولكل منها موعد. يذكّرك صحتك بكل جرعة في وقتها، بالعربية، ويحفظ سجلاً واضحاً تأخذه إلى طبيبك.",
   "sections": [
    {"h2": "كيف يساعدك على الالتزام بالدواء", "list": [
      "تذكير بكل جرعة في وقتها: مرة أو مرتين أو ثلاث مرات في اليوم، أو أسبوعياً، أو عند الحاجة.",
      "زر واحد لتسجيل الجرعة، وسجل يوضح ما أخذته وما فاتك خلال الأسبوع.",
      "تنبيه قبل نفاد العلبة لتشتري الجديدة في وقتها.",
      "تنبيه إلى بعض التداخلات المعروفة بين الأدوية التي أضفتها، لتسأل عنها الصيدلي.",
      "أدويتك الحالية في قائمة واحدة تريها للطبيب أو للصيدلي."]},
    {"h2": "مناسب لكبار السن", "paras": [
      "خط كبير، وكلمات عربية واضحة، وخطوات قليلة. ويستطيع أحد أفراد العائلة متابعة أدوية والديه من هاتفه بعد موافقتهما."]},
    {"h2": "ما الذي لا يفعله", "paras": [
      "لا يحدد لك جرعة ولا يغيّر وصفة. يذكّرك بما وصفه طبيبك فقط، ولا تتوقف عن دواء أو تعدّل جرعته دون الرجوع إليه."]},
   ],
   "faqs": [
    {"q": "هل تطبيق تذكير الدواء مجاني؟", "a": "نعم، صحتك مجاني للجميع على أندرويد وآيفون."},
    {"q": "هل يعمل التذكير دون إنترنت؟", "a": "نعم. التذكيرات تُضبط على هاتفك نفسه، فتصلك في وقتها حتى لو انقطع الإنترنت."},
    {"q": "هل أستطيع إضافة أدوية والديّ؟", "a": "نعم. يمكنك إضافة أفراد العائلة ومتابعة أدويتهم، بعد موافقتهم."},
    {"q": "هل يقترح عليّ أدوية؟", "a": "لا. التطبيق لا يصف أدوية ولا جرعات، ويذكّرك فقط بما وصفه طبيبك."}],
  },
  "en": {
   "title": "Free pill reminder app in Arabic and English",
   "desc": "A medicine reminder that alerts you to every dose on time, logs what you took and what you missed, and warns before a box runs out. Sihtak is free on Android and iPhone.",
   "keywords": "pill reminder app, medication reminder app free, medicine alarm app, Arabic pill reminder, medication tracker for elderly parents, Sihtak",
   "h1": "Never miss a dose again",
   "sub": "Blood pressure, diabetes, thyroid, vitamins, each with its own time. Sihtak reminds you of every dose on time and keeps a clear log to show your doctor.",
   "sections": [
    {"h2": "How it helps you stay on track", "list": [
      "A reminder for every dose on time: once, twice or three times a day, weekly, or as needed.",
      "One tap to log a dose, and a log of what you took and missed this week.",
      "A warning before a box runs out, so you buy the next one in time.",
      "A flag for some well-known interactions between the medicines you add, to ask your pharmacist about.",
      "Your current medicines in one list to show a doctor or pharmacist."]},
    {"h2": "Made for older parents too", "paras": [
      "Large text, clear words and few steps. A family member can follow their parents' medicines from their own phone, with the parents' agreement."]},
    {"h2": "What it does not do", "paras": [
      "It does not set a dose or change a prescription. It reminds you of what your doctor prescribed, and you should not stop or change a medicine without asking them."]},
   ],
   "faqs": [
    {"q": "Is the pill reminder free?", "a": "Yes, Sihtak is free for everyone on Android and iPhone."},
    {"q": "Do reminders work without internet?", "a": "Yes. Reminders are scheduled on the phone itself, so they arrive on time even when the connection drops."},
    {"q": "Can I add my parents' medicines?", "a": "Yes. You can add family members and follow their medicines, with their agreement."},
    {"q": "Does it suggest medicines?", "a": "No. The app never prescribes medicines or doses; it only reminds you of what your doctor prescribed."}],
  }},
 {"slug": "family-health", "shots": ["family", "meds", "labs"],
  "ar": {
   "title": "تابع صحة والديك من أي مكان: تطبيق صحة العائلة",
   "desc": "أنت في بلد وأهلك في بلد آخر. تابع أدوية والديك والتزامهما بها وقراءات الضغط والسكر من هاتفك، بموافقتهما. تطبيق صحتك مجاني على أندرويد وآيفون.",
   "keywords": "متابعة صحة الوالدين عن بعد, تطبيق صحة العائلة, متابعة أدوية كبار السن, تطبيق لمتابعة صحة الأهل, صحة الأم والأب, تطبيق صحتك",
   "h1": "اطمئن على أهلك أينما كنت",
   "sub": "كثيرون منا يعيشون بعيداً عن والديهم، ويسألون كل يوم: هل أخذت أمي دواءها؟ كم كانت قراءة الضغط؟ صحتك يجمع صحة العائلة في مكان واحد.",
   "sections": [
    {"h2": "ماذا ترى من هاتفك", "list": [
      "قائمة أدوية والديك ومواعيدها، وما أُخذ منها وما فات.",
      "آخر قراءات الضغط والسكر والوزن التي يسجلانها.",
      "نسبة الالتزام بالدواء، وعدد جرعات اليوم التي أُخذت من المطلوب.",
      "ملف صحي مختصر لكل فرد: الأمراض المزمنة، والحساسية، والأدوية الحالية."]},
    {"h2": "بموافقتهما، وبخصوصية", "paras": [
      "لا يُضاف أحد إلى عائلتك دون أن يقبل الدعوة من هاتفه. ويستطيع كل فرد إيقاف المشاركة متى شاء. بياناتكم لا تباع لأي جهة."]},
    {"h2": "خطوة الإعداد الأولى", "paras": [
      "ثبّت التطبيق على هاتفك وهاتف والدك أو والدتك، ثم أرسل دعوة العائلة من داخل التطبيق. الإعداد كله يأخذ دقائق، ويمكنك إضافة الأدوية بنفسك نيابة عنهما."]},
   ],
   "faqs": [
    {"q": "هل يجب أن يملك والداي هاتفاً ذكياً؟", "a": "نعم، ليقبلا الدعوة ويسجلا الجرعات. ويمكنك أنت إدخال الأدوية والإعداد نيابة عنهما."},
    {"q": "هل تطبيق صحة العائلة مجاني؟", "a": "نعم، صحتك مجاني للجميع على أندرويد وآيفون."},
    {"q": "هل يعمل إن كنت في بلد ووالداي في بلد آخر؟", "a": "نعم. المتابعة تتم عبر الإنترنت، فلا يهم أين يعيش كل فرد."},
    {"q": "هل يرى أفراد العائلة كل بياناتي؟", "a": "لا. كل فرد يتحكم بما يشاركه، ويستطيع إيقاف المشاركة متى شاء."}],
  },
  "en": {
   "title": "Look after your parents' health from anywhere",
   "desc": "You live in one country and your parents in another. Follow their medicines, adherence and blood pressure and sugar readings from your phone, with their agreement. Free.",
   "keywords": "monitor elderly parents health remotely, family health app, track parents medication app, caregiver app, Arabic family health app, Sihtak",
   "h1": "Look after your family from wherever you are",
   "sub": "Many of us live far from our parents and ask every day: did Mum take her medicine? What was the blood pressure reading? Sihtak keeps the family's health in one place.",
   "sections": [
    {"h2": "What you see on your phone", "list": [
      "Your parents' medicines and times, and which doses were taken or missed.",
      "The latest blood pressure, sugar and weight readings they log.",
      "Their adherence rate, and how many of today's doses were taken.",
      "A short health profile for each person: long-term conditions, allergies and current medicines."]},
    {"h2": "With their agreement, and privately", "paras": [
      "Nobody joins your family without accepting the invite on their own phone, and anyone can stop sharing at any time. Your data is never sold."]},
    {"h2": "Setting it up", "paras": [
      "Install the app on your phone and your parent's phone, then send the family invite from inside the app. It takes minutes, and you can add their medicines for them."]},
   ],
   "faqs": [
    {"q": "Do my parents need a smartphone?", "a": "Yes, to accept the invite and log doses. You can enter their medicines and do the setup for them."},
    {"q": "Is the family health app free?", "a": "Yes, Sihtak is free for everyone on Android and iPhone."},
    {"q": "Does it work if we live in different countries?", "a": "Yes. Everything syncs over the internet, so it does not matter where each person lives."},
    {"q": "Can family members see all my data?", "a": "No. Each person controls what they share and can stop sharing at any time."}],
  }},
 {"slug": "download", "shots": ["home", "lab", "meds"],
  "ar": {
   "title": "تحميل تطبيق صحتك مجاناً للأندرويد والآيفون",
   "desc": "حمّل تطبيق صحتك المجاني من Google Play أو App Store في ثلاث خطوات: قراءة التحاليل بالعربية، وتذكير الدواء، والمساعد الصحي، وصحة العائلة.",
   "keywords": "تحميل تطبيق صحتك, تطبيق صحتك, صحتك Sihtak, تنزيل تطبيق صحتك للاندرويد, تطبيق صحتك للايفون, تطبيق صحي عربي مجاني",
   "h1": "حمّل تطبيق صحتك مجاناً",
   "sub": "تطبيق صحي عربي مجاني على أندرويد وآيفون: يشرح تحاليلك، ويذكّرك بأدويتك، ويجيب أسئلتك الصحية، ويجمع صحة عائلتك في مكان واحد.",
   "sections": [
    {"h2": "ماذا تجد داخل التطبيق", "list": [
      "قارئ التحاليل: صوّر تقريرك واقرأ شرحه بالعربية.",
      "منبه الأدوية: تذكير بكل جرعة وسجل لما أخذته.",
      "المساعد الصحي: اسأل بالعربية واحصل على إجابة واضحة ومتى تراجع الطبيب.",
      "صحة العائلة: تابع أدوية والديك وقراءاتهما بموافقتهما.",
      "قراءات الضغط والسكر والوزن، وأدوات تحويل الوحدات."]},
    {"h2": "تثبيته سهل وخفيف", "paras": [
      "يعمل على معظم هواتف أندرويد وآيفون الحديثة، وواجهته عربية بالكامل مع خيار الإنجليزية. ولا يطلب بطاقة دفع، ولا يعرض إعلانات."]},
   ],
   "faqs": [
    {"q": "هل تطبيق صحتك مجاني؟", "a": "نعم، مجاني للجميع وبدون إعلانات."},
    {"q": "لماذا لا أجد التطبيق حين أبحث عن صحتك في المتجر؟", "a": "توجد تطبيقات أخرى بأسماء قريبة. ابحث عن Sihtak أو افتح الرابط في هذه الصفحة من هاتفك ليأخذك إلى التطبيق مباشرة."},
    {"q": "هل يعمل التطبيق في بلدي؟", "a": "التطبيق متاح في المتاجر في معظم الدول العربية وخارجها، وواجهته بالعربية والإنجليزية."},
    {"q": "كيف أحذف حسابي إن أردت؟", "a": "من الإعدادات داخل التطبيق، أو من صفحة حذف الحساب في موقعنا. تحذف بياناتك كلها."}],
  },
  "en": {
   "title": "Download Sihtak free for Android and iPhone",
   "desc": "Get the free Sihtak app from Google Play or the App Store in three steps: lab results explained, pill reminders, a health assistant and family health in one place.",
   "keywords": "download Sihtak, Sihtak app, Sihtak صحتك, Arabic health app free, health app Android iPhone Arabic",
   "h1": "Download Sihtak, free",
   "sub": "A free Arabic and English health app for Android and iPhone: it explains your lab results, reminds you of your medicines, answers health questions and keeps your family's health in one place.",
   "sections": [
    {"h2": "What is inside the app", "list": [
      "Lab reader: photograph your report and read it explained in plain language.",
      "Pill reminder: an alert for every dose and a log of what you took.",
      "Health assistant: ask in Arabic or English and get a clear answer, plus when to see a doctor.",
      "Family health: follow your parents' medicines and readings, with their agreement.",
      "Blood pressure, sugar and weight readings, and unit converters."]},
    {"h2": "Quick and light to install", "paras": [
      "It runs on most recent Android phones and iPhones, fully in Arabic with English as an option. No card, no ads."]},
   ],
   "faqs": [
    {"q": "Is Sihtak free?", "a": "Yes, free for everyone and without ads."},
    {"q": "Why can I not find it by searching صحتك in the store?", "a": "Other apps use similar names. Search for Sihtak, or open the link on this page on your phone to go straight to the app."},
    {"q": "Is it available in my country?", "a": "It is in the stores in most Arab countries and beyond, in Arabic and English."},
    {"q": "How do I delete my account?", "a": "From Settings inside the app, or from the delete account page on our website. All your data is deleted."}],
  }},
]

LBL = {
 "ar": {"steps": "التثبيت في ثلاث خطوات", "shots": "من داخل التطبيق", "faq": "أسئلة شائعة",
        "play": "حمّل من Google Play", "ios": "حمّل من App Store", "free": "مجاني · عربي · بدون إعلانات",
        "qr": "على الكمبيوتر؟ امسح الرمز بكاميرا هاتفك", "more": "اقرأ أيضاً", "home": "الرئيسية"},
 "en": {"steps": "Install in three steps", "shots": "Inside the app", "faq": "Questions", "play": "Get it on Google Play",
        "ios": "Download on the App Store", "free": "Free · Arabic and English · No ads",
        "qr": "On a computer? Scan with your phone camera", "more": "See also", "home": "Home"},
}

CSS = """<style>
.lp-hero{display:grid;gap:28px;align-items:center;grid-template-columns:1.1fr .9fr;max-width:1100px;margin:0 auto;padding:110px 24px 40px}
.lp-hero h1{font-size:clamp(30px,4.4vw,50px);line-height:1.2;margin:10px 0 14px}
.lp-hero p.lp-sub{font-size:18px;line-height:1.8;opacity:.85;margin:0 0 22px}
.lp-btns{display:flex;flex-wrap:wrap;gap:12px}
.lp-free{display:block;margin-top:14px;font-size:14px;opacity:.7}
.lp-phone{justify-self:center;max-width:300px;width:100%;border-radius:34px;border:8px solid #12233A;background:#12233A}
.lp-phone img{display:block;width:100%;height:auto;border-radius:26px}
.lp-steps{counter-reset:s;list-style:none;padding:0;display:grid;gap:14px;grid-template-columns:repeat(3,1fr)}
.lp-steps li{counter-increment:s;padding:18px;border-radius:18px;background:var(--surface,rgba(58,157,146,.08));line-height:1.7}
.lp-steps li::before{content:counter(s);display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#3A9D92;color:#fff;font-weight:700;margin-inline-end:8px}
.lp-shots{display:grid;gap:16px;grid-template-columns:repeat(3,1fr)}
.lp-shots figure{margin:0}.lp-shots img{width:100%;height:auto;border-radius:22px;border:1px solid rgba(18,35,58,.12)}
.lp-shots figcaption{font-size:14px;opacity:.75;margin-top:8px;text-align:center}
.lp-qr{display:flex;gap:16px;align-items:center;margin-top:20px}.lp-qr img{width:112px;height:112px;border-radius:12px;background:#fff;padding:6px}
.lp-qr span{font-size:14px;opacity:.75}
.lp-more{display:flex;flex-wrap:wrap;gap:10px}.lp-more a{padding:10px 16px;border-radius:999px;border:1px solid rgba(58,157,146,.4);text-decoration:none}
@media (max-width:820px){.lp-hero{grid-template-columns:1fr;padding-top:96px}.lp-steps,.lp-shots{grid-template-columns:1fr}.lp-shots{grid-template-columns:repeat(2,1fr)}.lp-qr{display:none}}
</style>
"""


def urls(slug):
    return f"{SITE}/{slug}/", f"{SITE}/en/{slug}/"


def head(lang, p):
    c = p[lang]
    o = bt.L[lang]
    ar_url, en_url = urls(p["slug"])
    url = ar_url if lang == "ar" else en_url
    j = lambda d: json.dumps(d, ensure_ascii=False, separators=(", ", ": "))
    app_ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Sihtak صحتك",
              "operatingSystem": "Android, iOS", "applicationCategory": "HealthApplication",
              "inLanguage": ["ar", "en"], "description": c["desc"], "url": url,
              "downloadUrl": [PLAY, APPSTORE],
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "screenshot": [f"{SITE}/images/home/screens/{lang}/{s}.webp" for s in p["shots"]]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in c["faqs"]]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": LBL[lang]["home"], "item": f"{SITE}/" if lang == "ar" else f"{SITE}/en/"},
        {"@type": "ListItem", "position": 2, "name": c["h1"], "item": url}]}
    og = f"{SITE}/images/home/screens/{lang}/{p['shots'][0]}.webp"
    return "".join([
        "<!DOCTYPE html>\n" + o["htmltag"] + "\n<head>\n",
        '  <script async src="https://www.googletagmanager.com/gtag/js?id=G-JGTTBKMM4G"></script>\n',
        "  <script>\n    window.dataLayer = window.dataLayer || [];\n    function gtag(){dataLayer.push(arguments);}\n    gtag('js', new Date());\n    gtag('config', 'G-JGTTBKMM4G');\n  </script>\n",
        '  <script src="/analytics.js" defer></script>\n',
        '  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n',
        f'  <title>{e(serp_title(c["title"], " | " + o["site"]))} | {o["site"]}</title>\n',
        f'  <meta name="description" content="{e(serp_desc(c["desc"]), True)}">\n',
        f'  <meta name="keywords" content="{e(c["keywords"], True)}">\n',
        '  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">\n',
        '  <meta name="apple-itunes-app" content="app-id=6764330989">\n',
        f'  <link rel="canonical" href="{url}">\n',
        f'  <link rel="alternate" hreflang="ar" href="{ar_url}">\n  <link rel="alternate" hreflang="en" href="{en_url}">\n  <link rel="alternate" hreflang="x-default" href="{ar_url}">\n',
        f'  <meta property="og:title" content="{e(c["title"], True)}">\n',
        f'  <meta property="og:description" content="{e(c["desc"], True)}">\n  <meta property="og:type" content="website">\n',
        f'  <meta property="og:url" content="{url}">\n  <meta property="og:image" content="{bt.OG_IMAGE}">\n  <meta property="og:site_name" content="Sihtak">\n',
        f'  <meta property="og:locale" content="{o["oglocale"]}">\n',
        '  <meta name="twitter:card" content="summary_large_image">\n',
        '  <link rel="manifest" href="/manifest.json">\n  <meta name="theme-color" content="#ffffff" id="meta-theme-color">\n',
        '  <link rel="icon" type="image/png" href="/icon.png">\n  <link rel="apple-touch-icon" href="/icon.png">\n',
        f'  <link rel="preload" as="image" href="{og}">\n',
        f'  <link rel="stylesheet" href="/style.css?v={bt.ASSET_V}">\n  <link rel="stylesheet" href="/articles/article.css?v={bt.ASSET_V}">\n',
        f'  <script type="application/ld+json">{j(app_ld)}</script>\n',
        f'  <script type="application/ld+json">{j(faq_ld)}</script>\n',
        f'  <script type="application/ld+json">{j(crumb)}</script>\n',
        '  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n',
        '  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">\n',
        "  <script>(function(){var t=localStorage.getItem('sihtak-theme');if(t!=='dark'){document.documentElement.setAttribute('data-theme','light');}})();</script>\n",
        CSS, "</head>\n<body>\n"])


def nav(lang, slug):
    o = bt.L[lang]
    other = f"/en/{slug}/" if lang == "ar" else f"/{slug}/"
    other_label = "EN" if lang == "ar" else "عربي"
    return ('  <nav class="nav" role="navigation" aria-label="Main navigation">\n    <div class="nav-inner">\n'
        f'      <a href="{"/" if lang == "ar" else "/en/"}" class="nav-brand" aria-label="Sihtak Home">\n        <img src="/images/app-icon-112.webp" alt="" class="nav-logo" width="36" height="36">\n'
        f'        <span class="nav-name">{o["site"]}</span>\n      </a>\n      <div class="nav-actions">\n'
        f'        <a href="{o["articles_href"]}" class="art-nav-link">{o["articles_label"]}</a>\n'
        f'        <a href="{o["tools_href"]}" class="art-nav-link">{o["tools_label"]}</a>\n'
        f'        {bt.THEME_ICONS}\n        <a class="lang-btn" href="{other}" aria-label="Switch language">{other_label}</a>\n'
        '      </div>\n    </div>\n  </nav>\n')


def pic(lang, s, eager=False):
    alt = SHOT_ALT[lang][s]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source type="image/avif" srcset="/images/home/screens/{lang}/{s}.avif">'
            f'<img src="/images/home/screens/{lang}/{s}.webp" alt="{e(alt, True)}" width="600" height="1303" {load} decoding="async"></picture>')


def store_btns(lang, slug):
    l = LBL[lang]
    return (f'<div class="lp-btns"><a href="/app/?src=lp-{slug}" data-store="android" class="btn btn-primary">{l["play"]}</a>'
            f'<a href="/app/?src=lp-{slug}" data-store="ios" class="btn btn-ghost">{l["ios"]}</a></div>')


def page(lang, p):
    c, l, slug = p[lang], LBL[lang], p["slug"]
    out = [head(lang, p), nav(lang, slug), '  <main class="art-page">\n',
        '    <header class="lp-hero">\n      <div class="reveal">\n',
        f'        <h1>{e(c["h1"])}</h1>\n        <p class="lp-sub">{e(c["sub"])}</p>\n        {store_btns(lang, slug)}\n',
        f'        <span class="lp-free">{l["free"]}</span>\n',
        f'        <div class="lp-qr"><img src="/images/landing/qr-app.png" alt="QR" width="112" height="112" loading="lazy"><span>{l["qr"]}</span></div>\n',
        f'      </div>\n      <div class="lp-phone reveal">{pic(lang, p["shots"][0], True)}</div>\n    </header>\n',
        '    <article class="art-body">\n']
    for s in c["sections"]:
        out.append(f'      <section class="reveal">\n        <h2>{e(s["h2"])}</h2>\n')
        for para in s.get("paras", []):
            out.append(f'        <p>{e(para)}</p>\n')
        if s.get("list"):
            out.append('        <ul class="art-list">\n' + "".join(f'          <li>{e(li)}</li>\n' for li in s["list"]) + '        </ul>\n')
        out.append('      </section>\n')
    out.append(f'      <section class="reveal">\n        <h2>{l["shots"]}</h2>\n        <div class="lp-shots">'
               + "".join(f'<figure>{pic(lang, s)}<figcaption>{e(SHOT_ALT[lang][s])}</figcaption></figure>' for s in p["shots"])
               + '</div>\n      </section>\n')
    out.append(f'      <section class="reveal">\n        <h2>{l["steps"]}</h2>\n        <ol class="lp-steps">'
               + "".join(f"<li>{e(x)}</li>" for x in STEPS[lang]) + f'</ol>\n        {store_btns(lang, slug)}\n      </section>\n')
    out.append(f'      <section class="reveal">\n        <h2>{l["faq"]}</h2>\n')
    for f in c["faqs"]:
        out.append(f'        <h3>{e(f["q"])}</h3>\n        <p>{e(f["a"])}</p>\n')
    out.append('      </section>\n')
    others = [q for q in PAGES if q["slug"] != slug]
    pre = "/" if lang == "ar" else "/en/"
    out.append(f'      <section class="reveal">\n        <h2>{l["more"]}</h2>\n        <div class="lp-more">'
               + "".join(f'<a href="{pre}{q["slug"]}/">{e(q[lang]["h1"])}</a>' for q in others)
               + f'<a href="{bt.L[lang]["tools_href"]}">{bt.L[lang]["tools_label"]}</a></div>\n      </section>\n')
    out.append('    </article>\n  </main>\n')
    out.append(chrome_footer(lang))
    out.append(bt.SCRIPT_BLOCK)
    return "".join(out)


def qr():
    import qrcode
    d = os.path.join(BASE, "images", "landing")
    os.makedirs(d, exist_ok=True)
    img = qrcode.make(f"{SITE}/app/?src=qr-landing", box_size=8, border=2)
    img.save(os.path.join(d, "qr-app.png"))


def main():
    qr()
    for p in PAGES:
        for lang in ("ar", "en"):
            d = os.path.join(BASE, p["slug"]) if lang == "ar" else os.path.join(BASE, "en", p["slug"])
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(page(lang, p))
            print("  landing", lang, p["slug"])


if __name__ == "__main__":
    main()
