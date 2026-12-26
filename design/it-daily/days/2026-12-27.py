"""IT daily, Sun 27 Dec 2026: Office file password, default app, Gmail filters, Wi-Fi QR, screen recording.
Rows: 166-168 terra (10:00, 14:30, 17:00); 169-170 charcoal (19:00, 23:00)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itk import *  # noqa

DATE = "2026-12-27"
S = "نصيحة تقنية"
HOW = "هكذا نتعامل معها في SHWANI COMPANY"


def rows3(label, items, col):
    def r(t, n):
        return (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-top:2px solid rgba(128,128,128,.25);'
                f'font-size:32px;font-weight:700"><span>{t}</span><span style="color:{col};font-weight:800">{n}</span></div>')
    return (f'<div class="card z" style="position:relative;padding:48px 38px 20px"><span style="position:absolute;left:30px;top:-24px;background:{RO};color:{DK};'
            f'border-radius:30px;padding:8px 26px;font-size:28px;font-weight:800">{label}</span>' + "".join(r(t, n) for t, n in items) + '</div>')



def post(rowname, cover_title, label, items, col, line, lessons, how, ask, label2, save, size=72):
    R = row(rowname, 6)
    slides = [R.cover(S, cover_title, rows3(label, items, col), line, size=size)]
    for k, (t, text, ex) in enumerate(lessons, 1):
        kw = dict(example=ex[1], example_label=ex[0]) if ex else {}
        slides.append(R.lesson(k + 1, S, k, t, text, **kw))
    slides.append(R.closing(S, HOW, how, next_ep=(ask, label2), save=save, title_size=64))
    return slides


def cap(title, intro, steps, how, word, source, tags):
    return (f"{title}\n\n{intro}\n\n" + "\n".join(f"{k}. {s}" for k, s in enumerate(steps, 1))
            + f"\n\nهكذا نتعامل معها في SHWANI COMPANY: {how}\nاكتب «{word}» في التعليقات، أو راسلنا."
            + (f"\n\nالمصدر: {source}." if source else "") + f"\n\n{tags}")


def alts(title, lessons):
    return [title] + [f"الخطوة {k}: {t}" for k, (t, _, _) in enumerate(lessons, 1)] + ["كيف نتعامل معها في SHWANI COMPANY"]


# ---- 1. Office file password (terra)
T1 = "ملف مهم يفتحه<br>أي شخص؟"
L1 = [("افتح المعلومات", f"في {L('Word')} أو {L('Excel')} افتح الملف، ثم {L('File')} ثم {L('Info')}.", ("المسار", L("File › Info"))),
      ("اختر التشفير", f"اضغط {L('Protect Document')} في Word أو {L('Protect Workbook')} في Excel، ثم {L('Encrypt with Password')}.", None),
      ("اكتب الكلمة", "اكتب كلمة سر، ثم أعد كتابتها، ثم احفظ الملف.", None),
      ("لا تنسَها", "إذا ضاعت كلمة السر لا يمكن استرجاعها، فاحفظها في مكان آمن.", None)]
P1 = post("terra", T1, "قبل أن ترسله", [("الرواتب", "احمِه"), ("العقود", "احمِها"), ("بيانات الزبائن", "احمِها")], TL,
          "Word و Excel يقفلان الملف بكلمة سر.", L1,
          "نحمي الملفات الحساسة بكلمة سر، ونرسل الكلمة بطريق منفصل عن الملف.", "أي ملف تحميه أولاً؟",
          "اكتب «قفل» في التعليقات، أو راسلنا.", "احفظ المنشور، وأرسله لمن يدير ملفات الرواتب.")
C1 = dict(text=cap("ملف مهم يفتحه أي شخص؟", "Word و Excel يقفلان الملف بكلمة سر.",
          ["افتح الملف ثم File ثم Info.", "اضغط Protect Document في Word أو Protect Workbook في Excel، ثم Encrypt with Password.",
           "اكتب كلمة السر وأعد كتابتها، ثم احفظ الملف.", "إذا ضاعت كلمة السر لا يمكن استرجاعها، فاحفظها في مكان آمن."],
          "نحمي الملفات الحساسة بكلمة سر، ونرسل الكلمة بطريق منفصل عن الملف.", "قفل", "دعم Microsoft",
          "#نصائح_تقنية #أمن_المعلومات #Excel #Word #العراق"), alt=alts("ملف مهم يفتحه أي شخص؟", L1))

# ---- 2. default app (terra)
T2 = "الملف يفتح<br>ببرنامج آخر؟"
L2 = [("زر الفأرة الأيمن", f"اضغط على الملف بالزر الأيمن، ثم {L('Open with')}.", None),
      ("برنامج آخر", f"اختر {L('Choose another app')} ثم البرنامج الذي تريده.", None),
      ("ثبّت الاختيار", f"اضغط {L('Always')} حتى يفتح هذا النوع به في كل مرة.", ("في ويندوز 11", L("Always"))),
      ("من الإعدادات", f"ولأنواع كثيرة معاً: {L('Settings')} ثم {L('Apps')} ثم {L('Default apps')}.", ("المسار", L("Settings › Apps › Default apps")))]
P2 = post("terra", T2, "مثل هذه الأنواع", [("ملف مستند", L(".pdf")), ("صورة", L(".jpg")), ("فيديو", L(".mp4"))], TL,
          "غيّر البرنامج الافتراضي مرة واحدة.", L2,
          "نوحّد البرامج الافتراضية على أجهزة العمل حتى يرى الجميع الملف بالشكل نفسه.", "أي ملف يزعجك؟",
          "اكتب «فتح» في التعليقات، أو راسلنا.", "احفظ المنشور، وارجع إليه بعد أي تنصيب.")
C2 = dict(text=cap("الملف يفتح ببرنامج لا تريده؟", "غيّر البرنامج الافتراضي في ويندوز.",
          ["اضغط على الملف بالزر الأيمن ثم Open with.", "اختر Choose another app ثم البرنامج الذي تريده.",
           "اضغط Always حتى يُستعمل لهذا النوع دائماً.", "ولأنواع كثيرة: Settings ثم Apps ثم Default apps."],
          "نوحّد البرامج الافتراضية على أجهزة العمل.", "فتح", "دعم Microsoft",
          "#نصائح_تقنية #ويندوز #الحاسوب #ملفات #العراق"), alt=alts("الملف يفتح ببرنامج آخر؟", L2))

# ---- 3. Gmail filters (terra)
T3 = "بريد العمل<br>مختلط كله؟"
L3 = [("خيارات البحث", f"في Gmail على الحاسوب اضغط رمز {L('Show search options')} داخل خانة البحث.", None),
      ("حدّد الشرط", f"اكتب عنوان المرسل في خانة {L('From')}، أو كلمة في {L('Subject')}.", ("مثال", L("From: bank"))),
      ("أنشئ الفلتر", f"اضغط {L('Create filter')}.", None),
      ("اختر ما يحدث", f"مثلاً {L('Apply the label')} ليأخذ تصنيفاً، ثم اضغط {L('Create filter')}.", ("التصنيف", "فواتير"))]
P3 = post("terra", T3, "رتّبه تلقائياً", [("الفواتير", "تصنيف"), ("الزبائن", "تصنيف"), ("الإشعارات", "تصنيف")], TL,
          "فلاتر Gmail ترتّب البريد وحدها.", L3,
          "نصنّف بريد العمل إلى فواتير وزبائن ومتابعة، فلا تضيع رسالة مهمة.", "كم تصنيفاً تحتاج؟",
          "اكتب «ترتيب» في التعليقات، أو راسلنا.", "احفظ المنشور، وأرسله لمن بريده مزدحم.")
C3 = dict(text=cap("بريد العمل مختلط كله؟", "فلاتر Gmail ترتّب البريد وحدها.",
          ["على الحاسوب اضغط رمز Show search options داخل خانة البحث.", "اكتب عنوان المرسل أو كلمة من العنوان.",
           "اضغط Create filter.", "اختر Apply the label وحدّد التصنيف، ثم Create filter."],
          "نصنّف بريد العمل حتى لا تضيع رسالة مهمة.", "ترتيب", "مساعدة Gmail، «Create rules to filter your emails»",
          "#نصائح_تقنية #Gmail #البريد_الإلكتروني #العمل #العراق"), alt=alts("بريد العمل مختلط كله؟", L3))

# ---- 4. Wi-Fi QR (charcoal)
T4 = "ضيفك يسأل<br>عن رمز الواي فاي؟"
L4 = [("على أندرويد", f"من {L('Settings')} ثم {L('Network & internet')} ثم {L('Internet')}، اضغط شبكتك ثم {L('Share')}.", ("تنبيه", "الأسماء تختلف قليلاً بين الأجهزة.")),
      ("على آيفون", f"في {L('iOS 18')} أو أحدث: تطبيق {L('Passwords')} ثم {L('Wi-Fi')} ثم شبكتك.", ("ثم اضغط", L("Show Network QR Code"))),
      ("يصوّر الرمز", "يفتح ضيفك الكاميرا ويوجّهها على الرمز، ثم يضغط الانضمام.", None),
      ("انتبه", "الرمز يحمل كلمة السر، فلا تنشر صورته. وللمحلات تنفع شبكة ضيوف منفصلة.", None)]
P4 = post("charcoal", T4, "بلا إملاء الحروف", [("افتح", "شبكتك"), ("اعرض", "الرمز"), ("يصوّره", "فيتصل")], MU,
          "الهاتف يحوّل كلمة السر إلى رمز QR.", L4,
          "ننصح المحلات بشبكة ضيوف منفصلة عن أجهزة العمل، ومشاركتها برمز.", "كيف تعطي الرمز اليوم؟",
          "اكتب «ضيف» في التعليقات، أو راسلنا.", "احفظ المنشور، وأرسله لصاحب محل أو كافيه.", size=64)
C4 = dict(text=cap("ضيفك يسأل عن رمز الواي فاي؟", "شاركه برمز QR بلا إملاء.",
          ["أندرويد: Settings ثم Network & internet ثم Internet ثم شبكتك ثم Share.", "آيفون (iOS 18 أو أحدث): تطبيق Passwords ثم Wi-Fi ثم شبكتك ثم Show Network QR Code.",
           "يصوّر الضيف الرمز بالكاميرا ويضغط الانضمام.", "لا تنشر صورة الرمز لأنه يحمل كلمة السر."],
          "ننصح المحلات بشبكة ضيوف منفصلة عن أجهزة العمل.", "ضيف", "مساعدة Android ودليل Apple",
          "#نصائح_تقنية #واي_فاي #الهاتف #المحلات #العراق"), alt=alts("ضيفك يسأل عن رمز الواي فاي؟", L4))

# ---- 5. screen recording (single, charcoal)
R = row("charcoal")
P5 = [R.single(S, tips(R, ["افتح " + L("Snipping Tool") + " من قائمة ابدأ.",
                           "اختر " + L("Record") + " ثم " + L("New") + " وحدّد المنطقة.",
                           "اضغط " + L("Start") + "، وعند الانتهاء " + L("Stop") + " ثم احفظ."]),
               "تشرح خطوة<br>لزميلك؟ سجّلها",
               "هكذا نتعامل معها في SHWANI COMPANY: فيديو قصير للخطوة أوضح من شرح طويل، بلا بيانات خاصة على الشاشة.",
               ask="اكتب «تسجيل» في التعليقات، أو راسلنا.", title_size=64)]
C5 = dict(text=cap("تشرح خطوة لزميلك؟ سجّلها من الشاشة.", "في ويندوز 11 بأداة Snipping Tool.",
          ["افتح Snipping Tool من قائمة ابدأ.", "اختر Record ثم New وحدّد المنطقة.", "اضغط Start، وعند الانتهاء Stop ثم احفظ."],
          "فيديو قصير للخطوة، بلا بيانات خاصة على الشاشة.", "تسجيل", "Microsoft Windows Learning Center",
          "#نصائح_تقنية #ويندوز #تسجيل_الشاشة #العمل #العراق"), alt=["تشرح خطوة لزميلك؟ سجّل الشاشة بأداة Snipping Tool"])

POSTS = [("file-password", P1, C1), ("default-app", P2, C2), ("gmail-filters", P3, C3), ("wifi-qr", P4, C4), ("screen-record", P5, C5)]
TOPICS = ["حماية ملف Word أو Excel بكلمة سر", "تغيير البرنامج الافتراضي لفتح الملفات في ويندوز", "فلاتر وتصنيفات Gmail لترتيب البريد",
          "مشاركة الواي فاي برمز QR من الهاتف", "تسجيل الشاشة في ويندوز 11 بأداة Snipping Tool"]

STORIES = [
    dict(style="poll", chip="سؤال اليوم", q="عندك ملف حساس… حاطّله كلمة سر؟",
         sub="رواتب، عقود، أسماء زبائن.",
         options=["إي كلها مقفولة", "بعضها بس", "لا، ما أعرف شلون"]),
    dict(style="quiz", chip="سؤال اليوم", q="ضيفك گال: شنو رمز الواي فاي؟ شتسوي؟",
         sub="أكو طريقة بلا ما تقرا الحروف.",
         options=["أقرا الرمز حرف حرف", "أكتبه على ورقة", "أطلعله رمز QR"]),
    dict(style="evening", chip="سؤال الليلة", q="تريد تشرح لأحد خطوة بالحاسبة… شلون؟",
         sub="گلنا طريقتك.",
         options=["بالحچي على التلفون", "أدزله صور", "أسجّل الشاشة"]),
]

if __name__ == "__main__":
    run(DATE, POSTS, STORIES)
