"""Post 30: carousel «قبل أن تصمّم 4: أول 5 قطع يحتاجها محلّك الجديد», 7 slides. Row 10, terracotta (closes the row of 28-29).
Keeps the promise of post 28. Example = our «المنار» identity (Marwa, 14 Nov: «من أعمالنا» only). AI scenes: label on."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("terra", 7)
M = lambda n: A("almanar", n + ".jpg")
S = "قبل أن تصمّم · الحلقة 4"
PIECES = [
    ("02_logo_navy", "الشعار ونسخه", "كل ما بعده يُبنى عليه. اطلبه ملوّناً، وبلون واحد، وصغيراً بحجم صورة الحساب.", (0, 0)),
    ("03_storefront", "الواجهة", "أول ما يراه الزبون من الشارع، فيجب أن يُقرأ الاسم من بعيد.", (0, -.75)),
    ("05_cards", "بطاقة العمل", "يأخذها الزبون إلى البيت، فتذكّره بك حين يحتاجك.", (0, -1)),
    ("06_bags", "الكيس", "إعلان يمشي في الشارع مع كل زبون يخرج من محلّك.", (0, .1)),
    ("07_receipt", "دفتر الفواتير", "ورقة يحتفظ بها الزبون، تحمل اسمك وتجعل البيع رسمياً.", (0, 0)),
]
SLIDES = [R.cover(S, "أول 5 قطع<br>يحتاجها محلّك الجديد", R.band(M("01_logo"), h=620, shift=(0, .05)),
                  "قبل الهدايا والإعلانات، ابدأ بهذه. والمثال من أعمالنا: «المنار» للمجوهرات.", size=78)]
for i, (img, t, txt, sh) in enumerate(PIECES, 2):
    SLIDES.append(R.visual(i, S, R.band(M(img), h=700, badge=i - 1, shift=sh), t, txt))
SLIDES.append(R.closing(S, "أيّ قطعة<br>ينقصها محلّك؟", "اكتب رقمها في التعليقات، ونخبرك من أين تبدأ.",
                        save="احفظ المنشور، وأرسله لصاحب محل جديد.",
                        visual=spacer(36) + R.band(M("09_packaging"), h=380, inset=True, radius=30)))
if __name__ == "__main__":
    build(HERE, SLIDES)
