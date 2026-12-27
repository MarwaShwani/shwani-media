"""IT daily, Mon 28 Dec 2026: changed bank account scam, microphone, phone contacts backup, Gmail signature, Excel freeze panes.
Rows: 171 charcoal (10:00, completes 169-171); 172-174 teal (14:30, 17:00, 19:00); 175 sage (23:00)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itk import *  # noqa

DATE = "2026-12-28"
S = "نصيحة تقنية"
HOW = "هكذا نتعامل معها في SHWANI COMPANY"


def path(*steps):
    """Menu path as chips, left to right."""
    return L(" › ".join(steps))


def rows3(label, items, col):
    def r(t, n):
        return (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-top:2px solid rgba(128,128,128,.25);'
                f'font-size:32px;font-weight:700"><span>{t}</span><span style="color:{col};font-weight:800">{n}</span></div>')
    return (f'<div class="card z" style="position:relative;padding:48px 38px 20px"><span style="position:absolute;left:30px;top:-24px;background:{RO};color:{DK};'
            f'border-radius:30px;padding:8px 26px;font-size:28px;font-weight:800">{label}</span>' + "".join(r(t, n) for t, n in items) + '</div>')


def signature():
    """A made-up e-mail signature, drawn as it looks under a message."""
    return (f'<div class="card z" style="position:relative;padding:52px 40px 40px"><span style="position:absolute;left:30px;top:-24px;background:{RO};color:{DK};'
            f'border-radius:30px;padding:8px 26px;font-size:28px;font-weight:800">مثال من الخيال</span>'
            f'<div style="font-size:32px;font-weight:500;opacity:.75;padding-bottom:28px">مع التحية،</div>'
            f'<div style="display:flex;gap:32px;align-items:center;border-top:2px solid rgba(128,128,128,.3);padding-top:32px">'
            f'<span style="width:12px;height:150px;border-radius:6px;background:{TE};flex-shrink:0"></span>'
            f'<div><div style="font-size:44px;font-weight:800;line-height:1.4">سارة أحمد</div>'
            f'<div style="font-size:32px;font-weight:600;line-height:1.6">مديرة المبيعات، محل ياقوت</div>'
            f'<div class="ltr" style="font-size:30px;font-weight:500;line-height:1.6;opacity:.8;text-align:right">sara@example.com</div></div></div></div>')


def sheet():
    """Mini spreadsheet: the header row stays while the rows below have scrolled to 48."""
    head = "".join(f'<span style="padding:20px 24px">{t}</span>' for t in ("الزبون", "الطلب", "الحالة"))
    data = [("48", "نور", "بطاقات عمل", "جاهز"), ("49", "علي", "فلاير", "قيد العمل"), ("50", "هدى", "شعار", "جاهز")]
    g = "display:grid;grid-template-columns:90px 1fr 1.3fr 1.1fr;align-items:center"
    r = "".join(f'<div style="{g};font-size:32px;font-weight:600;border-top:2px solid rgba(128,128,128,.28)">'
                f'<span style="text-align:center;opacity:.6;font-size:28px">{n}</span>'
                + "".join(f'<span style="padding:20px 24px">{c}</span>' for c in cs) + '</div>' for n, *cs in data)
    return (f'<div class="card z" style="padding:0;overflow:hidden"><div style="{g};background:{TL};color:{CH};font-size:34px;font-weight:800">'
            f'<span style="text-align:center;font-size:28px">1</span>{head}</div>{r}</div>')


def post(rowname, cover_title, visual, line, lessons, how, ask, label2, save, size=72):
    R = row(rowname, len(lessons) + 2)
    slides = [R.cover(S, cover_title, visual(R) if callable(visual) else visual, line, size=size)]
    for k, (t, text, ex) in enumerate(lessons, 1):
        kw = dict(example=ex[1], example_label=ex[0]) if ex else {}
        slides.append(R.lesson(k + 1, S, k, t, text, **kw))
    slides.append(R.closing(S, HOW, how, next_ep=(ask, label2), save=save, title_size=64))
    return slides


def cap(title, intro, steps, how, word, source, tags):
    return (f"{title}\n\n{intro}\n\n" + "\n".join(f"{k}. {s}" for k, s in enumerate(steps, 1))
            + f"\n\nهكذا نتعامل معها في SHWANI COMPANY: {how}\nاكتب «{word}» في التعليقات، أو راسلنا."
            + f"\n\nالمصدر: {source}.\n\n{tags}")


def alts(title, lessons):
    return [title] + [f"الخطوة {k}: {t}" for k, (t, _, _) in enumerate(lessons, 1)] + ["كيف نتعامل معها في SHWANI COMPANY"]


# ---- 1. "our bank account changed" scam (charcoal, completes the row)
T1 = "رسالة من المورّد:<br>«تغيّر حسابنا البنكي»"
L1 = [("لا تحوّل فوراً", "المحتال ينتحل اسم مورّد تعرفه، أو يكتب من بريده المخترق، ويطلب التحويل إلى حساب جديد.", ("علامة خطر", "«حوّل اليوم، الأمر مستعجل»")),
      ("اتصل للتأكد", "اتصل بالمورّد على رقم محفوظ عندك من قبل.", ("انتبه", "لا تتصل بالرقم المكتوب في الرسالة نفسها.")),
      ("افحص العنوان", "اقرأ عنوان المرسل حرفاً حرفاً، فالفرق قد يكون صغيراً جداً.", ("قارن", L("company.com") + "<br>" + L("cornpany.com"))),
      ("إذا حوّلت", "اتصل بالبنك فوراً واطلب إيقاف التحويل، ثم أبلغ المورّد والجهات المختصة، واحفظ الرسائل دليلاً.", None)]
H1 = "أي تغيير في حساب الدفع نؤكده باتصال على رقم معروف، قبل أي تحويل."
P1 = post("charcoal", T1, lambda R: msg(R, "قسم الحسابات", "مرحباً، تغيّر حسابنا البنكي. نرجو تحويل الفاتورة القادمة إلى الحساب الجديد اليوم.", tag="مثال من الخيال", tag_bg=RO),
          "قد تكون عملية احتيال. تأكّد قبل أن تحوّل.", L1, H1, "من يؤكد التحويلات عندك؟",
          "اكتب «تأكيد» في التعليقات، أو راسلنا.", "احفظ المنشور، وأرسله لمن يدفع الفواتير في شركتك.", size=66)
C1 = dict(text=cap("وصلتك رسالة: «تغيّر حسابنا البنكي»؟", "قد تكون احتيالاً على الشركات. تأكّد قبل أن تحوّل.",
          ["لا تحوّل فوراً، خصوصاً إذا كان الطلب مستعجلاً.", "اتصل بالمورّد على رقم محفوظ عندك، لا على الرقم المكتوب في الرسالة.",
           "افحص عنوان المرسل حرفاً حرفاً.", "إذا حوّلت، فاتصل بالبنك فوراً واطلب إيقاف التحويل، ثم أبلغ الجهات المختصة."],
          H1, "تأكيد", "مركز شكاوى جرائم الإنترنت IC3 التابع لمكتب التحقيقات الفيدرالي الأمريكي",
          "#نصائح_تقنية #أمن_المعلومات #احتيال #الشركات #العراق"), alt=alts("رسالة من المورّد: تغيّر حسابنا البنكي", L1))

# ---- 2. microphone (teal)
T2 = "تتكلم في الاجتماع<br>ولا أحد يسمعك؟"
L2 = [("زر الكتم أولاً", "افحص زر الكتم على السماعة نفسها، ثم في برنامج الاجتماع.", None),
      ("اختر المايكروفون", f"من {L('Settings')} افتح إعدادات الصوت، وتحت {L('Input')} اختر الجهاز الصحيح.", ("المسار", path("Settings", "System", "Sound"))),
      ("جرّب صوتك", f"افتح المايكروفون من القائمة، واضغط {L('Start test')} وتكلّم، ثم {L('Stop test')} واسمع التسجيل.", ("الصوت ضعيف؟", "ارفع " + L("Input volume"))),
      ("اسمح للبرامج", f"شغّل {L('Microphone access')}.<br>ولبرامج سطح المكتب شغّل أيضاً:<br>{L('Let desktop apps access your microphone')}", ("المسار", path("Settings", "Privacy & security", "Microphone")))]
H2 = "نجرّب الصوت قبل الاجتماع المهم بدقائق، لا بعد أن يبدأ."
P2 = post("teal", T2, rows3("افحص بالترتيب", [("زر الكتم", "1"), ("الجهاز المختار", "2"), ("تجربة الصوت", "3"), ("إذن البرامج", "4")], TE),
          "أربعة فحوص في ويندوز 11.", L2, H2, "أي خطوة حلّت مشكلتك؟",
          "اكتب «صوت» في التعليقات، أو راسلنا.", "احفظ المنشور، وارجع إليه قبل اجتماعك القادم.")
C2 = dict(text=cap("تتكلم في الاجتماع ولا أحد يسمعك؟", "أربعة فحوص للمايكروفون في ويندوز 11.",
          ["افحص زر الكتم على السماعة وفي برنامج الاجتماع.", "من Settings ثم System ثم Sound، اختر المايكروفون الصحيح تحت Input.",
           "افتح المايكروفون واضغط Start test وتكلّم، ثم Stop test واسمع التسجيل.",
           "من Settings ثم Privacy & security ثم Microphone، شغّل Microphone access وLet desktop apps access your microphone."],
          H2, "صوت", "دعم Microsoft", "#نصائح_تقنية #ويندوز #مايكروفون #اجتماعات #العراق"), alt=alts("تتكلم في الاجتماع ولا أحد يسمعك؟", L2))

# ---- 3. phone contacts (teal)
T3 = "إذا ضاع هاتفك،<br>هل تضيع الأسماء؟"
L3 = [("اعرف أين تُحفظ", "الأسماء المحفوظة في ذاكرة الهاتف أو الشريحة وحدها قد تضيع معها.", ("الحل", "احفظها في حسابك.")),
      ("على أندرويد", f"من إعدادات الهاتف: {L('Google')} ثم {L('All services')} ثم {L('Google Contacts sync')}.", ("تنبيه", "الأسماء تختلف قليلاً بين الأجهزة.")),
      ("شغّل النسخ", f"اختر حسابك ثم {L('View settings')}، وشغّل خيار نسخ أسماء الجهاز والشريحة.", ("الخيار", L("Backup device-only &<br>SIM contacts automatically"))),
      ("على آيفون", f"من الإعدادات اضغط اسمك ثم {L('iCloud')}، ثم اعرض كل التطبيقات وشغّل {L('Contacts')}.", ("المسار", path("Settings", "iCloud", "See All", "Contacts"))),
      ("تأكّد", "افتح حسابك من جهاز آخر وابحث عن اسم أضفته حديثاً.", ("لحساب جوجل", L("contacts.google.com")))]
H3 = "نحفظ أسماء زبائن العمل في حساب العمل، لا في هاتف موظف واحد."
P3 = post("teal", T3, rows3("أين أسماؤك الآن؟", [("ذاكرة الهاتف وحدها", "قد تضيع"), ("الشريحة وحدها", "قد تضيع"), ("حسابك", "ترجع معك")], TE),
          "احفظها في حسابك، فترجع على الهاتف الجديد.", L3, H3, "أين تحفظ أسماء زبائنك؟",
          "اكتب «أسماء» في التعليقات، أو راسلنا.", "احفظ المنشور، وأرسله لمن غيّر هاتفه.")
C3 = dict(text=cap("إذا ضاع هاتفك، هل تضيع الأسماء؟", "احفظ جهات الاتصال في حسابك، فترجع على الهاتف الجديد.",
          ["الأسماء المحفوظة في الهاتف أو الشريحة وحدها قد تضيع معها.",
           "أندرويد: الإعدادات ثم Google ثم All services ثم Google Contacts sync.",
           "اختر حسابك ثم View settings، وشغّل Backup device-only & SIM contacts automatically.",
           "آيفون: الإعدادات ثم اسمك ثم iCloud ثم See All، وشغّل Contacts.", "تأكّد من جهاز آخر أن الأسماء ظهرت في حسابك."],
          H3, "أسماء", "مساعدة جهات اتصال Google ودعم Apple", "#نصائح_تقنية #الهاتف #جهات_الاتصال #أندرويد #العراق"), alt=alts("إذا ضاع هاتفك، هل تضيع الأسماء؟", L3))

# ---- 4. Gmail signature (teal)
T4 = "بريدك للزبون<br>ينتهي بلا اسم؟"
L4 = [("افتح الإعدادات", f"في Gmail على الحاسوب اضغط رمز الإعدادات، ثم {L('See all settings')}.", None),
      ("اكتب التوقيع", f"انزل إلى قسم {L('Signature')} واكتب توقيعك. يمكنك إضافة شعار صغير.", ("يكفي", "الاسم، المنصب، الشركة، طريق التواصل")),
      ("اختر متى يظهر", "حدّد التوقيع الافتراضي للرسائل الجديدة وللردود.", None),
      ("احفظ وجرّب", f"اضغط {L('Save Changes')} أسفل الصفحة، ثم أرسل رسالة إلى نفسك وافتحها من الهاتف.", None)]
H4 = "توقيع واحد لكل الفريق، بالترتيب نفسه وبألوان هوية الشركة."
P4 = post("teal", T4, signature(), "توقيع ثابت يعرّف بك في كل رسالة.", L4, H4, "ماذا تكتب في توقيعك؟",
          "اكتب «توقيع» في التعليقات، أو راسلنا.", "احفظ المنشور، وأرسله لفريقك.")
C4 = dict(text=cap("بريدك للزبون ينتهي بلا اسم؟", "أضف توقيعاً ثابتاً في Gmail من الحاسوب.",
          ["اضغط رمز الإعدادات ثم See all settings.", "في قسم Signature اكتب الاسم والمنصب والشركة وطريق التواصل.",
           "حدّد التوقيع الافتراضي للرسائل الجديدة وللردود.", "اضغط Save Changes، ثم أرسل رسالة إلى نفسك للتجربة."],
          H4 + "\nالمثال في الصورة من الخيال.", "توقيع", "مساعدة Gmail", "#نصائح_تقنية #Gmail #البريد_الإلكتروني #هوية_بصرية #العراق"), alt=alts("بريدك للزبون ينتهي بلا اسم؟", L4))

# ---- 5. Excel freeze panes (single, sage)
R = row("sage")
H5 = "نثبّت العناوين في كل جدول طويل قبل أن نشاركه مع الفريق."
P5 = [R.single(S, sheet() + spacer(26) + tips(R, ["افتح تبويب " + L("View") + " ثم " + L("Freeze Panes") + ".",
                                                   "اختر " + L("Freeze Top Row") + " لتثبيت الصف الأول."]),
               "جدولك طويل<br>والعناوين تختفي؟",
               f"هكذا نتعامل معها في SHWANI COMPANY: {H5}",
               ask="اكتب «جدول» في التعليقات، أو راسلنا.", title_size=64)]
C5 = dict(text=cap("جدول Excel طويل والعناوين تختفي؟", "ثبّت صف العناوين حتى يبقى ظاهراً وأنت تنزل.",
          ["افتح تبويب View ثم Freeze Panes.", "اختر Freeze Top Row لتثبيت الصف الأول.",
           "لتثبيت صفوف وأعمدة معاً: اضغط الخلية التي تحت الصفوف وبعد الأعمدة، ثم Freeze Panes.", "للإلغاء: Unfreeze Panes من المكان نفسه."],
          H5 + "\nأسماء الجدول في الصورة من الخيال.", "جدول", "دعم Microsoft", "#نصائح_تقنية #Excel #إكسل #العمل #العراق"),
          alt=["جدول Excel بصف عناوين ثابت، وخطوتا التثبيت: View ثم Freeze Panes ثم Freeze Top Row"])

POSTS = [("bank-change-scam", P1, C1), ("microphone", P2, C2), ("contacts-backup", P3, C3), ("email-signature", P4, C4), ("excel-freeze", P5, C5)]
TOPICS = ["رسالة «تغيّر حسابنا البنكي»: احتيال الفواتير على الشركات", "المايكروفون لا يعمل في الاجتماع (ويندوز 11)",
          "حفظ جهات الاتصال في الحساب حتى لا تضيع مع الهاتف", "توقيع البريد في Gmail", "تثبيت صف العناوين في Excel: Freeze Panes"]

STORIES = [
    dict(style="poll", chip="سؤال اليوم", q="إجتك رسالة: حسابنا البنكي تغيّر، حوّل عالجديد! شتسوي؟",
         sub="الرسالة باسم واحد تشتغل وياه.",
         options=["أحوّل وأخلص", "أخابره عالرقم المحفوظ عندي", "أرد عالرسالة وأسأله"]),
    dict(style="quiz", chip="سؤال اليوم", q="تحچي بالاجتماع ومحد يسمعك! شنو أول شي تفحصه؟",
         sub="صارت ويا الكل.",
         options=["زر الكتم", "إعدادات الصوت", "أطلع وأدخل من جديد"]),
    dict(style="evening", chip="سؤال الليلة", q="إذا ضاع تلفونك هسه… أسماء زبائنك وين محفوظة؟",
         sub="فكّر بيها قبل لا تصير.",
         options=["بحسابي، ترجع كلها", "بالتلفون بس", "ما أدري والله"]),
]

if __name__ == "__main__":
    run(DATE, POSTS, STORIES)
