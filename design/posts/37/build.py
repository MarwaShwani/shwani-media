"""Post 37: carousel «هل يحتاج محلّك موقعاً؟ 5 علامات», 7 slides. Row 13, milky. Websites service (Marwa, 6 and 9 Nov); no price."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("milky", 7)
S = "المواقع الإلكترونية"
signs = ('<div class="z" style="display:flex;flex-direction:column;gap:16px">'
         + "".join(f'<div class="card" style="display:flex;align-items:center;gap:22px;padding:22px 30px;font-size:34px;font-weight:700">'
                   f'{R.num(k, 56)}{t}</div>' for k, t in enumerate(("نفس الأسئلة كل يوم", "لا يجدونك في البحث", "منتجات لا يتسع لها منشور",
                                                                      "زبائن بلغة أخرى", "تريد أن تبدو رسمياً"), 1)) + '</div>')
SLIDES = [
    R.cover(S, "هل يحتاج محلّك<br>موقعاً؟", signs, "5 علامات تقول لك: نعم، حان الوقت.", size=80),
    R.lesson(2, S, 1, "نفس الأسئلة كل يوم", "متى تفتح؟ أين أنتم؟ ماذا تبيعون؟ صفحة واحدة تجيب عنها كلها، ليلاً ونهاراً.",
             example="«هل تفتحون يوم الجمعة؟»", example_label="سؤال تسمعه كثيراً"),
    R.lesson(3, S, 2, "يبحثون عنك ولا يجدونك", "من يكتب اسم محلّك أو خدمتك في Google يجد غيرك، لأن حسابك في انستغرام لا يظهر هناك دائماً."),
    R.lesson(4, S, 3, "أكثر مما يتسع له منشور", "منتجات كثيرة، أو خدمات بتفاصيل، يضيع أكثرها بين المنشورات. في الموقع لكل شيء صفحته."),
    R.lesson(5, S, 4, "زبائنك يتكلمون لغة أخرى", "إن أردت زبائن من مدينة أخرى أو بلد آخر، فموقع بلغتين يكلّم كل زبون بلغته.",
             example='عربي <span class="ltr">·</span> <span class="ltr">English</span>', example_label="موقع واحد بلغتين"),
    R.lesson(6, S, 5, "تريد أن تبدو رسمياً", "الشركات والمؤسسات تبحث عن موقعك قبل أن تتعامل معك، ورابط باسم محلّك يعطيها الثقة."),
    R.closing(S, "كم علامة عندك؟", "اكتب رقمها في التعليقات.",
              save="نصمّم المواقع للأفراد والمحلات والشركات، بأكثر من لغة. احفظ المنشور، وأرسله لصاحب محل."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
