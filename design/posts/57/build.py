"""Post 57 (Sat 19 Dec 21:00): single image «أيّ مادة تراجع أولاً؟». Terracotta row. Free booklets, all 7 subjects."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("terra")
SUBJ = ["الطبيعيات", "الرياضيات", "اللغة العربية", "اللغة الإنكليزية", "التربية الإسلامية", "صيانة الحاسوب", "المعالجات الدقيقة"]
grid = ('<div class="z" style="display:grid;grid-template-columns:1fr 1fr;gap:14px">'
        + "".join(f'<div class="card" style="padding:18px 24px;font-size:34px;font-weight:700;display:flex;gap:16px;align-items:center">{R.num(k, 52)}{t}</div>'
                  for k, t in enumerate(SUBJ, 1)) + '</div>')
SLIDES = [R.single("ملازمنا المجانية", grid, "أيّ مادة<br>تراجع أولاً؟",
                   "الثالث المهني، فرع صيانة الحاسوب. ملزمة لكل مادة، مع الأسئلة الوزارية.",
                   ask="اكتب رقم المادة في التعليقات، ونرسل لك ملزمتها مجاناً.", gap=50, title_size=84)]
if __name__ == "__main__":
    build(HERE, SLIDES)
