"""Post 35: carousel «اختبر سيرتك: 6 أسئلة», 8 slides. Row 12, slate. A yes/no self-check; count the yeses in the comments."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("slate", 8)
S = "السيرة الذاتية"
yn = ('<div class="z" style="display:flex;gap:22px">'
      + "".join(f'<span class="card" style="padding:22px 56px;font-size:44px;font-weight:800">{w}</span>' for w in ("نعم", "لا"))
      + '</div>')
Q = [
    ("اسمك وطريقة التواصل في أعلى الصفحة؟", "بريد إلكتروني باسمك، ورقم يعمل، ومدينتك. أول سطر يقرؤه صاحب العمل.",
     "husseinahmed@gmail.com"),
    ("صفحة واحدة؟", "إن كانت خبرتك قصيرة، فصفحة واحدة تكفي وتُقرأ كلها.", None),
    ("كل خبرة تبدأ بفعل؟", "«نظّمتُ، درّبتُ، بِعتُ» أوضح من «كنت مسؤولاً عن».", "نظّمتُ جدول المخزن الأسبوعي."),
    ("فيها رقم واحد على الأقل؟", "الرقم يثبت ما فعلته: كم زبوناً، كم مشروعاً، كم شهراً.", "خدمتُ 40 زبوناً في اليوم."),
    ("غيّرتها لكل وظيفة؟", "قدّم المهارات التي يطلبها الإعلان، وأخّر ما لا علاقة له به.", None),
    ("بلا أخطاء إملائية؟", "اقرأها بصوت عالٍ، أو أعطها لصديق قبل أن ترسلها.", None),
]
SLIDES = [R.cover(S, "اختبر سيرتك<br>في 6 أسئلة", yn, "أجب بنعم أو لا، وعُدّ إجاباتك بـ«نعم».", size=84)]
for k, (q, t, ex) in enumerate(Q, 1):
    SLIDES.append(R.lesson(k + 1, S, k, q, t, example=ex, example_label="مثال من الخيال" if ex else "مثال"))
SLIDES.append(R.closing(S, "كم «نعم» عندك؟", "اكتب رقمك من 6 في التعليقات. وإن أردت سيرة جديدة، ابحث في تيليغرام عن: "
                        '<span class="ltr" style="font-weight:800">Sira_Thatiya_CV_bot</span>',
                        save="احفظ المنشور، وأرسله لمن يبحث عن عمل."))
if __name__ == "__main__":
    build(HERE, SLIDES)
