"""Add five single-analyte converter pages (10 Dec 2026).
Factors are standard SI conversion factors; cut-offs are attributed to the body
that set them. Run once: python content/_add_converters_2026_12_10.py"""
import json, re

P = "content/converters.json"
c = json.load(open(P, encoding="utf-8"))
tmpl = c[0]
ICON, CHIP_AR, CHIP_EN = tmpl["icon"], tmpl["chip_ar"], tmpl["chip_en"]

def conv(slug, preset, cu, su, f, sd, cd, cv, sv, related, ar, en):
    return {"slug": slug, "preset": preset, "conv": cu, "si": su, "f": f, "si_dec": sd, "conv_dec": cd,
            "conv_values": cv, "si_values": sv, "related": related, "ar": ar, "en": en,
            "js": "labunit.js", "icon": ICON, "chip_ar": CHIP_AR, "chip_en": CHIP_EN}

NEW = [
 conv("vitamin-d-nmol-to-ng", "vitd", "ng/mL", "nmol/L", 2.496, 0, 0,
  [10, 12, 20, 30, 40, 50, 60, 80, 100], [25, 30, 40, 50, 60, 75, 100, 125, 150, 250],
  ["vitamin-d-blood-test", "rickets-vitamin-d-children", "sun-exposure-skin-and-vitamin-d"],
  {"title": "تحويل فيتامين د من nmol/L إلى ng/mL: حاسبة وجدول",
   "h1": "تحويل فيتامين د بين nmol/L و ng/mL",
   "desc": "حوّل نتيجة فيتامين د (25-OH) من nmol/L إلى ng/mL بالقسمة على 2.5، وبالعكس. حاسبة فورية وجدول للقيم الشائعة، مع حدود النقص المعتمدة.",
   "keywords": "تحويل فيتامين د من nmol إلى ng, فيتامين د nmol/l, فيتامين د ng/ml, 25 OH vitamin D, تحويل وحدات فيتامين د, جدول فيتامين د",
   "intro": "تكتب مختبرات الخليج وأوروبا نتيجة فيتامين د غالباً بوحدة nmol/L، وتكتبها مختبرات أخرى بوحدة ng/mL، فيبدو الرقم نفسه مختلفاً تماماً. أدخل رقمك واختر الاتجاه.",
   "howto": ["1 ng/mL من فيتامين د (25-OH) يساوي نحو 2.5 nmol/L. لتحويل nmol/L إلى ng/mL اقسم على 2.5، وللعكس اضرب فيها.",
             "مثال: 50 nmol/L تساوي نحو 20 ng/mL، و75 nmol/L تساوي نحو 30 ng/mL.",
             "وفق الأكاديمية الوطنية للطب الأمريكية (IOM): أقل من 12 ng/mL (30 nmol/L) نقص واضح، و20 ng/mL (50 nmol/L) فأكثر كافٍ لمعظم الناس. وتستخدم بعض الجهات والمختبرات حداً أعلى هو 30 ng/mL (75 nmol/L)، لذا راجع المرجع المطبوع في تقريرك."],
   "faqs": [{"q": "كم يساوي 50 nmol/L من فيتامين د بوحدة ng/mL؟", "a": "يساوي نحو 20 ng/mL، وهو الحد الذي تعدّه الأكاديمية الوطنية للطب الأمريكية كافياً لمعظم الناس."},
            {"q": "لماذا يبدو رقم فيتامين د عندي كبيراً جداً؟", "a": "على الأرجح لأن مختبرك يكتبه بوحدة nmol/L، والرقم فيها أكبر بنحو مرتين ونصف من الرقم بوحدة ng/mL. القيمة نفسها لا تتغير."},
            {"q": "هل يمكن أن يكون فيتامين د مرتفعاً أكثر من اللازم؟", "a": "نعم، والتسمم نادر ويحدث غالباً مع جرعات مكمّلات عالية جداً لفترة طويلة. القيم فوق 100 ng/mL (250 nmol/L) تستدعي مراجعة الطبيب."}]},
  {"title": "Vitamin D nmol/L to ng/mL converter, with chart",
   "h1": "Convert vitamin D between nmol/L and ng/mL",
   "desc": "Convert a vitamin D (25-OH) result from nmol/L to ng/mL by dividing by 2.5, and back. Instant calculator, a table of common values and the deficiency cut-offs.",
   "keywords": "vitamin d nmol/l to ng/ml, vitamin d converter, 25 oh vitamin d conversion, vitamin d ng/ml to nmol/l, vitamin d units",
   "intro": "Labs in the Gulf and Europe usually report vitamin D in nmol/L, others in ng/mL, so the same level can look completely different. Enter your number and pick a direction.",
   "howto": ["1 ng/mL of vitamin D (25-OH) is about 2.5 nmol/L. Divide nmol/L by 2.5 to get ng/mL, and multiply for the reverse.",
             "Example: 50 nmol/L is about 20 ng/mL, and 75 nmol/L is about 30 ng/mL.",
             "US National Academy of Medicine (IOM): under 12 ng/mL (30 nmol/L) is deficient, and 20 ng/mL (50 nmol/L) or more is adequate for most people. Some bodies and labs use a higher bar of 30 ng/mL (75 nmol/L), so check the range printed on your report."],
   "faqs": [{"q": "What is 50 nmol/L of vitamin D in ng/mL?", "a": "About 20 ng/mL, the level the US National Academy of Medicine considers adequate for most people."},
            {"q": "Why does my vitamin D number look so high?", "a": "Your lab probably reports it in nmol/L, where the number is about two and a half times bigger than in ng/mL. The level itself is the same."},
            {"q": "Can vitamin D be too high?", "a": "Yes, though toxicity is rare and usually follows very high supplement doses for a long time. Levels above 100 ng/mL (250 nmol/L) should be discussed with a doctor."}]}),
 conv("uric-acid-umol-to-mg", "uric", "mg/dL", "µmol/L", 59.48, 0, 1,
  [3, 4, 5, 6, 6.8, 7, 8, 9, 10], [180, 240, 300, 360, 400, 420, 480, 540, 600],
  ["uric-acid-test-gout", "gout-treatment-diet", "kidney-stones-guide"],
  {"title": "تحويل حمض اليوريك من µmol/L إلى mg/dL: حاسبة وجدول",
   "h1": "تحويل حمض اليوريك (Uric acid) بين µmol/L و mg/dL",
   "desc": "حوّل حمض اليوريك من µmol/L (أو umol/L) إلى mg/dL بالقسمة على 59.5، وبالعكس. حاسبة فورية وجدول للقيم الشائعة، مع الهدف المعتمد لمرضى النقرس.",
   "keywords": "تحويل حمض اليوريك من umol إلى mg, uric acid umol/l to mg/dl, حمض اليوريك µmol/L, تحويل اليوريك اسيد, النقرس, جدول حمض اليوريك",
   "intro": "تكتب بعض المختبرات حمض اليوريك بوحدة µmol/L (وتُكتب أحياناً umol/L)، وتكتبه أخرى بوحدة mg/dL. أدخل رقمك واختر الاتجاه لترى القيمة بالوحدة الأخرى.",
   "howto": ["1 mg/dL من حمض اليوريك يساوي نحو 59.5 µmol/L. لتحويل µmol/L إلى mg/dL اقسم على 59.5، وللعكس اضرب فيها.",
             "مثال: 360 µmol/L تساوي نحو 6 mg/dL، و420 µmol/L تساوي نحو 7 mg/dL.",
             "يبدأ حمض اليوريك بالتبلور في السوائل عند نحو 6.8 mg/dL (400 µmol/L). وتوصي الكلية الأمريكية لأمراض الروماتيزم (ACR) بأن يبقى عند مرضى النقرس الذين يتلقون علاجاً خافضاً أقل من 6 mg/dL (360 µmol/L). ارتفاعه وحده دون أعراض لا يعني نقرساً."],
   "faqs": [{"q": "كم يساوي 400 µmol/L من حمض اليوريك بوحدة mg/dL؟", "a": "يساوي نحو 6.7 mg/dL، وهو قريب من الحد الذي يبدأ عنده التبلور."},
            {"q": "هل µmol/L و umol/L الوحدة نفسها؟", "a": "نعم. الحرف اليوناني µ يعني micro، وتكتبه بعض المختبرات والأجهزة u لأنه أسهل في الطباعة."},
            {"q": "هل ارتفاع حمض اليوريك يعني أنني مصاب بالنقرس؟", "a": "لا. كثيرون لديهم ارتفاع دون أي أعراض ولا يحتاجون علاجاً دوائياً. النقرس تشخيص يضعه الطبيب بناءً على نوبات الألم والفحص."}]},
  {"title": "Uric acid umol/L to mg/dL converter (µmol/L), with chart",
   "h1": "Convert uric acid between µmol/L and mg/dL",
   "desc": "Convert uric acid from µmol/L (umol/L) to mg/dL by dividing by 59.5, and back. Instant calculator, a table of common values and the gout treatment target.",
   "keywords": "uric acid umol/l to mg/dl, uric acid converter, uric acid µmol/L to mg/dL, uric acid mg/dl to umol/l, gout uric acid target",
   "intro": "Some labs report uric acid in µmol/L (often printed umol/L), others in mg/dL. Enter your number and pick a direction.",
   "howto": ["1 mg/dL of uric acid is about 59.5 µmol/L. Divide µmol/L by 59.5 to get mg/dL, and multiply for the reverse.",
             "Example: 360 µmol/L is about 6 mg/dL, and 420 µmol/L is about 7 mg/dL.",
             "Uric acid starts to crystallise in body fluids at about 6.8 mg/dL (400 µmol/L). The American College of Rheumatology (ACR) recommends keeping it under 6 mg/dL (360 µmol/L) in people with gout on urate-lowering treatment. A high level without symptoms is not gout."],
   "faqs": [{"q": "What is 400 µmol/L of uric acid in mg/dL?", "a": "About 6.7 mg/dL, close to the level at which uric acid starts to crystallise."},
            {"q": "Are µmol/L and umol/L the same unit?", "a": "Yes. The Greek letter µ means micro, and many labs and devices print it as u because it is easier to type."},
            {"q": "Does high uric acid mean I have gout?", "a": "No. Many people have a raised level with no symptoms and need no medicine for it. Gout is diagnosed by a doctor from attacks of joint pain and examination."}]}),
 conv("hemoglobin-g-l-to-g-dl", "hgb", "g/dL", "g/L", 10, 0, 1,
  [7, 8, 9, 10, 11, 12, 13, 14, 15, 16], [70, 80, 90, 100, 110, 120, 130, 140, 150, 160],
  ["cbc-blood-test-explained", "anemia-in-pregnancy", "ferritin-test-iron-stores"],
  {"title": "تحويل الهيموجلوبين من g/L إلى g/dL: حاسبة وجدول",
   "h1": "تحويل الهيموجلوبين (HGB) بين g/L و g/dL",
   "desc": "حوّل الهيموجلوبين من g/L إلى g/dL بالقسمة على 10، وبالعكس، ومن mmol/L أيضاً. حاسبة فورية وجدول، مع حدود فقر الدم وفق منظمة الصحة العالمية.",
   "keywords": "تحويل الهيموجلوبين من g/l إلى g/dl, الهيموجلوبين g/L, نسبة الهيموجلوبين الطبيعية, HGB g/dl, تحويل وحدات الهيموجلوبين, فقر الدم",
   "intro": "تكتب مختبرات كثيرة في الخليج وأوروبا الهيموجلوبين بوحدة g/L فيظهر الرقم مثل 125، بينما تكتبه أخرى بوحدة g/dL فيظهر 12.5. أدخل رقمك واختر الاتجاه.",
   "howto": ["1 g/dL يساوي 10 g/L. لتحويل g/L إلى g/dL اقسم على 10، وللعكس اضرب في 10. وإن كان تقريرك بوحدة mmol/L فاضربه في 1.611 لتحصل على g/dL.",
             "مثال: 118 g/L تساوي 11.8 g/dL.",
             "وفق منظمة الصحة العالمية: يُعدّ فقر الدم موجوداً إذا كان الهيموجلوبين أقل من 13 g/dL (130 g/L) عند الرجال، وأقل من 12 g/dL (120 g/L) عند النساء غير الحوامل، وأقل من 11 g/dL (110 g/L) عند الحوامل. والتشخيص وتحديد السبب للطبيب."],
   "faqs": [{"q": "كم يساوي 120 g/L من الهيموجلوبين بوحدة g/dL؟", "a": "يساوي 12 g/dL، وهو الحد الأدنى الطبيعي للنساء غير الحوامل وفق منظمة الصحة العالمية."},
            {"q": "تقريري يكتب الهيموجلوبين بوحدة mmol/L، كيف أحوّله؟", "a": "اضرب الرقم في 1.611 لتحصل على g/dL. مثلاً 8 mmol/L تساوي نحو 12.9 g/dL."},
            {"q": "متى يكون انخفاض الهيموجلوبين خطيراً؟", "a": "القيم الأقل من 7 g/dL (70 g/L)، أو أي انخفاض مع ضيق نفس أو ألم صدر أو دوخة شديدة أو نزف، تستدعي مراجعة طبية عاجلة."}]},
  {"title": "Hemoglobin g/L to g/dL converter, with chart",
   "h1": "Convert haemoglobin (HGB) between g/L and g/dL",
   "desc": "Convert haemoglobin from g/L to g/dL by dividing by 10, and back, plus mmol/L. Instant calculator, a table of values and the WHO anaemia cut-offs.",
   "keywords": "hemoglobin g/l to g/dl, haemoglobin converter, hgb g/dl to g/l, hemoglobin mmol/l to g/dl, hemoglobin units",
   "intro": "Many labs in the Gulf and Europe report haemoglobin in g/L, so it reads like 125, while others use g/dL and print 12.5. Enter your number and pick a direction.",
   "howto": ["1 g/dL equals 10 g/L. Divide g/L by 10 to get g/dL, and multiply for the reverse. If your report uses mmol/L, multiply by 1.611 to get g/dL.",
             "Example: 118 g/L is 11.8 g/dL.",
             "WHO cut-offs: anaemia is present below 13 g/dL (130 g/L) in men, below 12 g/dL (120 g/L) in non-pregnant women and below 11 g/dL (110 g/L) in pregnancy. Diagnosis and finding the cause are for a doctor."],
   "faqs": [{"q": "What is 120 g/L of haemoglobin in g/dL?", "a": "12 g/dL, the WHO lower limit for non-pregnant women."},
            {"q": "My report shows haemoglobin in mmol/L. How do I convert it?", "a": "Multiply by 1.611 to get g/dL. For example, 8 mmol/L is about 12.9 g/dL."},
            {"q": "When is low haemoglobin dangerous?", "a": "Values below 7 g/dL (70 g/L), or any drop with breathlessness, chest pain, severe dizziness or bleeding, need urgent medical review."}]}),
 conv("calcium-mmol-to-mg", "calcium", "mg/dL", "mmol/L", 0.2495, 2, 1,
  [7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5, 11, 12], [1.8, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.75, 3.0],
  ["calcium-and-pth-test", "vitamin-d-blood-test", "osteoporosis-bone-health"],
  {"title": "تحويل الكالسيوم من mmol/L إلى mg/dL: حاسبة وجدول",
   "h1": "تحويل الكالسيوم في الدم بين mmol/L و mg/dL",
   "desc": "حوّل الكالسيوم الكلي من mmol/L إلى mg/dL بالقسمة على 0.25 (أي الضرب في 4)، وبالعكس. حاسبة فورية وجدول للقيم الشائعة.",
   "keywords": "تحويل الكالسيوم من mmol إلى mg, الكالسيوم mmol/l, calcium mmol/l to mg/dl, نسبة الكالسيوم الطبيعية في الدم, تحويل وحدات الكالسيوم",
   "intro": "تكتب بعض المختبرات الكالسيوم بوحدة mmol/L فيظهر رقم مثل 2.3، وتكتبه أخرى بوحدة mg/dL فيظهر نحو 9.2. أدخل رقمك واختر الاتجاه.",
   "howto": ["1 mmol/L من الكالسيوم يساوي نحو 4 mg/dL (بدقة 4.008). لتحويل mmol/L إلى mg/dL اضرب في 4، وللعكس اقسم عليها.",
             "مثال: 2.3 mmol/L تساوي نحو 9.2 mg/dL.",
             "يقع الكالسيوم الكلي عند البالغين عادةً بين نحو 8.5 و10.5 mg/dL (2.1 إلى 2.6 mmol/L)، ويختلف المرجع قليلاً بين المختبرات. وتتأثر النتيجة بمستوى الألبومين، لذلك قد يطلب الطبيب الكالسيوم المصحَّح أو المتأيّن."],
   "faqs": [{"q": "كم يساوي 2.5 mmol/L من الكالسيوم بوحدة mg/dL؟", "a": "يساوي نحو 10 mg/dL، وهو ضمن المعدل الطبيعي في معظم المختبرات."},
            {"q": "ما الفرق بين الكالسيوم الكلي والمتأيّن؟", "a": "الكلي يشمل الكالسيوم المرتبط بالبروتين والحر معاً، أما المتأيّن فهو الجزء الحر النشط فقط. حين يكون الألبومين منخفضاً قد يبدو الكلي منخفضاً بينما المتأيّن طبيعي."},
            {"q": "هل يمكن استخدام المعامل نفسه للكالسيوم المتأيّن؟", "a": "نعم، المعامل نفسه (نحو 4) يصلح للتحويل، لكن المدى الطبيعي للمتأيّن مختلف وأقل، فاعتمد على المرجع المطبوع في تقريرك."}]},
  {"title": "Calcium mmol/L to mg/dL converter, with chart",
   "h1": "Convert blood calcium between mmol/L and mg/dL",
   "desc": "Convert total calcium from mmol/L to mg/dL by multiplying by 4 (divide by 0.25), and back. Instant calculator and a table of common values.",
   "keywords": "calcium mmol/l to mg/dl, calcium converter, serum calcium conversion, calcium mg/dl to mmol/l, calcium units",
   "intro": "Some labs report calcium in mmol/L, so it reads like 2.3, while others use mg/dL and print about 9.2. Enter your number and pick a direction.",
   "howto": ["1 mmol/L of calcium is about 4 mg/dL (4.008 exactly). Multiply mmol/L by 4 to get mg/dL, and divide for the reverse.",
             "Example: 2.3 mmol/L is about 9.2 mg/dL.",
             "Adult total calcium usually sits between about 8.5 and 10.5 mg/dL (2.1 to 2.6 mmol/L), and the range differs slightly between labs. Albumin affects the result, so a doctor may ask for corrected or ionised calcium."],
   "faqs": [{"q": "What is 2.5 mmol/L of calcium in mg/dL?", "a": "About 10 mg/dL, within the normal range at most labs."},
            {"q": "What is the difference between total and ionised calcium?", "a": "Total calcium includes protein-bound and free calcium; ionised is only the free, active part. When albumin is low, total calcium can look low while ionised calcium is normal."},
            {"q": "Does the same factor work for ionised calcium?", "a": "Yes, the factor of about 4 converts it too, but the normal range for ionised calcium is different and lower, so go by the range on your report."}]}),
 conv("bilirubin-umol-to-mg", "bili", "mg/dL", "µmol/L", 17.1, 0, 1,
  [0.3, 0.5, 1, 1.2, 2, 3, 5, 10, 15, 20], [5, 10, 17, 21, 34, 50, 85, 170, 250, 340],
  ["liver-function-tests-guide", "liver-enzymes-alt-ast", "newborn-jaundice"],
  {"title": "تحويل البيليروبين من µmol/L إلى mg/dL: حاسبة وجدول",
   "h1": "تحويل البيليروبين بين µmol/L و mg/dL",
   "desc": "حوّل البيليروبين من µmol/L (umol/L) إلى mg/dL بالقسمة على 17.1، وبالعكس. حاسبة فورية وجدول للقيم الشائعة عند الكبار وحديثي الولادة.",
   "keywords": "تحويل البيليروبين من umol إلى mg, البيليروبين µmol/L, bilirubin umol/l to mg/dl, الصفار عند الرضع, تحويل وحدات البيليروبين, نسبة الصفار",
   "intro": "تكتب مختبرات كثيرة البيليروبين (الصفار) بوحدة µmol/L، بينما تُكتب جداول صفار حديثي الولادة غالباً بوحدة mg/dL. أدخل رقمك واختر الاتجاه.",
   "howto": ["1 mg/dL من البيليروبين يساوي نحو 17.1 µmol/L. لتحويل µmol/L إلى mg/dL اقسم على 17.1، وللعكس اضرب فيها.",
             "مثال: 34 µmol/L تساوي نحو 2 mg/dL، و255 µmol/L تساوي نحو 15 mg/dL.",
             "عند البالغين يكون البيليروبين الكلي عادةً أقل من نحو 1.2 mg/dL (21 µmol/L)، ويظهر اصفرار العين غالباً فوق 2.5 إلى 3 mg/dL. أما عند حديثي الولادة فحدّ العلاج يعتمد على عمر الطفل بالساعات وعوامل الخطر، ويحدده الطبيب من مخطط خاص لا من رقم واحد."],
   "faqs": [{"q": "كم يساوي 200 µmol/L من البيليروبين بوحدة mg/dL؟", "a": "يساوي نحو 11.7 mg/dL."},
            {"q": "هل يصلح هذا التحويل لصفار حديثي الولادة؟", "a": "نعم، المعامل نفسه يصلح لكل الأعمار. لكن قرار العلاج الضوئي عند الرضيع يعتمد على عمره بالساعات وعوامل أخرى، فلا تعتمد على الرقم وحده."},
            {"q": "متى يكون صفار الرضيع حالة طارئة؟", "a": "إذا ظهر الصفار في أول 24 ساعة، أو امتد إلى البطن والساقين، أو صار الطفل خاملاً أو يرفض الرضاعة، فاذهب إلى الطوارئ فوراً."}]},
  {"title": "Bilirubin umol/L to mg/dL converter (µmol/L), with chart",
   "h1": "Convert bilirubin between µmol/L and mg/dL",
   "desc": "Convert bilirubin from µmol/L (umol/L) to mg/dL by dividing by 17.1, and back. Instant calculator and a table of common values for adults and newborns.",
   "keywords": "bilirubin umol/l to mg/dl, bilirubin converter, bilirubin µmol/L to mg/dL, neonatal bilirubin conversion, bilirubin mg/dl to umol/l",
   "intro": "Many labs report bilirubin in µmol/L, while newborn jaundice charts are often in mg/dL. Enter your number and pick a direction.",
   "howto": ["1 mg/dL of bilirubin is about 17.1 µmol/L. Divide µmol/L by 17.1 to get mg/dL, and multiply for the reverse.",
             "Example: 34 µmol/L is about 2 mg/dL, and 255 µmol/L is about 15 mg/dL.",
             "In adults total bilirubin is usually under about 1.2 mg/dL (21 µmol/L), and yellow eyes usually appear above 2.5 to 3 mg/dL. In newborns the treatment threshold depends on the baby's age in hours and risk factors, read by a doctor from a dedicated chart, not from one number."],
   "faqs": [{"q": "What is 200 µmol/L of bilirubin in mg/dL?", "a": "About 11.7 mg/dL."},
            {"q": "Does this conversion work for newborn jaundice?", "a": "Yes, the factor is the same at every age. But the decision on phototherapy depends on the baby's age in hours and other factors, so do not rely on the number alone."},
            {"q": "When is newborn jaundice an emergency?", "a": "If jaundice appears in the first 24 hours, spreads to the belly and legs, or the baby becomes sleepy or refuses feeds, go to emergency at once."}]}),
]

have = {x["slug"] for x in c}
for n in NEW:
    if n["slug"] not in have:
        c.append(n)
json.dump(c, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# labunit.js presets
J = "tools/js/labunit.js"
js = open(J, encoding="utf-8").read()
if "vitd:" not in js:
    js = js.replace("    bun:          { ar: 'نتروجين اليوريا (BUN)', en: 'Blood urea nitrogen (BUN)', conv: 'mg/dL', si: 'mmol/L', f: 0.357 }\n",
     "    bun:          { ar: 'نتروجين اليوريا (BUN)', en: 'Blood urea nitrogen (BUN)', conv: 'mg/dL', si: 'mmol/L', f: 0.357 },\n"
     "    vitd:         { ar: 'فيتامين د (25-OH)', en: 'Vitamin D (25-OH)', conv: 'ng/mL', si: 'nmol/L', f: 2.496 },\n"
     "    uric:         { ar: 'حمض اليوريك', en: 'Uric acid', conv: 'mg/dL', si: 'µmol/L', f: 59.48 },\n"
     "    hgb:          { ar: 'الهيموجلوبين (HGB)', en: 'Haemoglobin (HGB)', conv: 'g/dL', si: 'g/L', f: 10 },\n"
     "    calcium:      { ar: 'الكالسيوم', en: 'Calcium', conv: 'mg/dL', si: 'mmol/L', f: 0.2495 },\n"
     "    bili:         { ar: 'البيليروبين', en: 'Bilirubin', conv: 'mg/dL', si: 'µmol/L', f: 17.1 }\n")
    js = js.replace("function decimals(unit) { return unit === 'µmol/L' ? 0 : 2; }",
                    "function decimals(unit) { return (unit === 'µmol/L' || unit === 'nmol/L' || unit === 'g/L') ? 0 : 2; }")
    open(J, "w", encoding="utf-8").write(js)

# dropdown options in the builder
B = "build_tools.py"
b = open(B, encoding="utf-8").read()
if '("vitd"' not in b:
    b = b.replace('("urea", "اليوريا (Urea)"), ("bun", "نتروجين اليوريا (BUN)")]',
                  '("urea", "اليوريا (Urea)"), ("bun", "نتروجين اليوريا (BUN)"),\n'
                  '                ("vitd", "فيتامين د (25-OH)"), ("uric", "حمض اليوريك"), ("hgb", "الهيموجلوبين (HGB)"), ("calcium", "الكالسيوم"), ("bili", "البيليروبين")]')
    b = b.replace('("urea", "Urea"), ("bun", "Blood urea nitrogen (BUN)")]',
                  '("urea", "Urea"), ("bun", "Blood urea nitrogen (BUN)"),\n'
                  '            ("vitd", "Vitamin D (25-OH)"), ("uric", "Uric acid"), ("hgb", "Haemoglobin (HGB)"), ("calcium", "Calcium"), ("bili", "Bilirubin")]')
    open(B, "w", encoding="utf-8").write(b)
print("converters:", len(c))
