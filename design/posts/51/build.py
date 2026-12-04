"""Post 51 (Wed 16 Dec 21:00): single image «إيميل طلب الوظيفة في 5 أسطر». Slate row. Example names invented (said on screen)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("slate")
rows_ = [("الموضوع", "طلب وظيفة مساعد فني، علي أحمد"), ("التحية", "السلام عليكم،"),
         ("السطر 1", "أتقدّم لوظيفة مساعد فني التي أعلنتم عنها."), ("السطر 2", "أرفقتُ سيرتي الذاتية وخطاب التغطية، ملف PDF."),
         ("الختام", "شكراً لوقتكم، علي أحمد")]
mail = ('<div class="z card" style="padding:44px 44px;display:flex;flex-direction:column;gap:26px">'
        + "".join(f'<div style="display:flex;gap:22px;align-items:baseline"><b style="font-size:26px;color:{TE};width:130px;flex-shrink:0">{k}</b>'
                  f'<span style="font-size:36px;font-weight:600;line-height:1.5">{v}</span></div>' for k, v in rows_) + '</div>')
SLIDES = [R.single("سيرتك وعملك", mail, "إيميل طلب الوظيفة<br>في 5 أسطر",
                   "موضوع واضح، وسطران، والملفات PDF باسمك. والأسماء هنا من الخيال.",
                   ask="احفظ الصورة، واستعملها في أول إيميل ترسله.", gap=50, title_size=74)]
if __name__ == "__main__":
    build(HERE, SLIDES)
