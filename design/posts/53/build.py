"""Post 53 (Thu 17 Dec 21:00): carousel «5 أسئلة يسألها زبونك قبل أن يتصل بك», 7 slides. Milky row. Website service, no price."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("milky", 7)
S = "موقع لمحلّك"
qs = ('<div class="z" style="display:flex;flex-direction:column;gap:14px">'
      + "".join(f'<div class="card" style="padding:20px 30px;font-size:34px;font-weight:700;display:flex;gap:18px;align-items:center">{R.num(k, 52)}{t}</div>'
                for k, t in enumerate(["ماذا تبيعون؟", "أين أنتم؟", "متى تفتحون؟", "هل أثق بكم؟", "كيف أطلب؟"], 1)) + '</div>')
SLIDES = [
    R.cover(S, "5 أسئلة يسألها زبونك<br>قبل أن يتصل بك", qs, "إذا أجاب موقعك عنها، يصلك الزبون وقد قرّر.", size=76),
    R.lesson(2, S, 1, "«ماذا تبيعون؟»", "صور حقيقية لما تبيعه أو تصنعه، مرتّبة في أقسام، وسطر تحت كل صورة."),
    R.lesson(3, S, 2, "«أين أنتم؟»", "العنوان مكتوباً، وخريطة تُفتح على الهاتف بلمسة، وصورة للواجهة يعرفها من الشارع."),
    R.lesson(4, S, 3, "«متى تفتحون؟»", "أيام العمل وساعاته في مكان ظاهر، وتُحدَّث في الأعياد والعطل."),
    R.lesson(5, S, 4, "«هل أثق بكم؟»", "آراء زبائن حقيقيين بإذنهم، وصور أعمال سابقة، ومن أنتم في سطرين."),
    R.lesson(6, S, 5, "«كيف أطلب؟»", "زر واحد واضح للطلب أو التواصل، في أول الصفحة وآخرها، وبلغة زبونك أو بلغتين."),
    R.closing(S, "موقع يجيب<br>قبل أن يُسأل", "نصمّم مواقع للأفراد والمحلات والشركات، بأكثر من لغة. اكتب «موقع» في التعليقات، ونرسل لك التفاصيل.",
              save="احفظ المنشور، وأرسله لصاحب محل."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
