"""Post 56 (Sat 19 Dec 12:30): carousel «ماذا نقدّم للطلاب؟», 4 slides. Terracotta row. No price."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("terra", 4)
S = "للطلاب"
SLIDES = [
    R.cover(S, "طالب أو خرّيج؟<br>هذا ما نقدّمه لك", R.sheets([page_img(b, 1) for b in ("gram", "phys", "math", "comp")], h=560, rot=(-6, -2, 2, 6), gap=-130),
            "من أول ملزمة إلى أول وظيفة. اسحب لترى الخمسة.", size=80),
    R.points(2, S, "وأنت تدرس", [
        ("ملازم مبسطة، مجاناً", "كل مواد الثالث المهني، فرع صيانة الحاسوب، مع الأسئلة الوزارية."),
        ("مساعدة في البحث ومشروع التخرج", "التنسيق والمراجع، ولا نكتب البحث بدلاً منك."),
        ("تصميم عرض المناقشة", "شرائح واضحة من محتواك أنت."),
    ]),
    R.points(3, S, "وبعد التخرج", [
        ("السيرة وخطاب التغطية", 'من هاتفك، عبر بوت <span class="ltr">Sira_Thatiya_CV_bot</span>'),
        ("موقع بورتفوليو", "رابط يجمع أعمالك، تضعه بجانب سيرتك."),
    ], last=False),
    R.closing(S, "أيّها تحتاج الآن؟", "اكتب اسمه في التعليقات، ونرسل لك التفاصيل في الرسائل.",
              save="احفظ المنشور، وأرسله لزميلك."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
