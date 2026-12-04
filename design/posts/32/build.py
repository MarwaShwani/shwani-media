"""Post 32: carousel «ملزمة القواعد المبسطة», 7 slides. Row 11, sage. Free on request.
Pages from the copy without the teacher's name (Marwa, 14 Nov). No page with a «تصحيح» box is shown readable."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("sage", 7)
B = lambda n: page_img("gram", n)
CH_ = "ملازمنا المجانية"
SLIDES = [
    R.cover(CH_, "ملزمة القواعد<br>المبسطة", R.sheets([B(1)], h=640, rot=(3,)),
            "قواعد اللغة العربية للسادس المهني، شرح مبسط لتدرس وحدك. مجاناً."),
    R.visual(2, CH_, R.sheets([B(3), B(52), B(60)], h=700, rot=(-6, 0, 6), gap=-170),
             "17 درساً في 3 أقسام", "القواعد، ثم فوائد إملائية ونحوية، ثم الأدب، في 80 صفحة."),
    R.visual(3, CH_, R.crop_sheet(B(4), (.03, .03, .97, .295)),
             "الفكرة باختصار أولاً", "كل درس يبدأ بسطرين يقولان لك ما ستتعلّمه، قبل القاعدة."),
    R.visual(4, CH_, R.sheets([B(11)], h=700, rot=(-3,)),
             "القاعدة في خطوات", "خطوات مرقّمة تطبّقها على كل مثال، ثم مخطط يلخّص الدرس في صورة واحدة."),
    R.visual(5, CH_, R.sheets([B(53)], h=700, rot=(3,)),
             "الهمزة بلا حيرة", "متى تُكتب همزة قطع ومتى همزة وصل، وأين تُكتب في وسط الكلمة وآخرها."),
    R.visual(6, CH_, R.sheets([B(64), B(71)], h=700, rot=(-4, 4), gap=-120),
             "الأدب: الشعراء والكتّاب", "حياة كل أديب وأشهر أعماله، وجدول يجمعهم للمراجعة قبل الامتحان."),
    R.closing(CH_, "اكتب «قواعد»<br>في التعليقات", "ونرسل لك الملزمة كاملة في الرسائل، ملف PDF مجاناً.",
              next_ep=("وعندنا أيضاً", "الرياضيات · الطبيعيات · صيانة الحاسوب"),
              visual=spacer(30) + R.sheets([page_img(b, 1) for b in ("comp", "phys", "math")], h=330, rot=(-6, 0, 6), gap=-40),
              save="احفظ المنشور، وأرسله لزميلك في الصف."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
