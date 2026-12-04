"""Post 42: single image «ملازم كل المواد جاهزة». Row 14, teal.
Marwa, 4 Dec: all the booklets are done and ready for whoever asks: the third stage, computer maintenance
branch, with the ministerial questions: physics, Arabic, English, Islamic education, computer maintenance,
microprocessors, mathematics. (Replaces «أيّ مادة نبسّطها بعدها؟».)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("teal")
SUBJ = ["الطبيعيات", "الرياضيات", "اللغة العربية", "اللغة الإنكليزية", "التربية الإسلامية", "صيانة الحاسوب", "المعالجات الدقيقة"]
covers = [page_img(b, 1) for b in ("comp", "gram", "phys", "math")]
fan = R.sheets(covers, h=340, rot=(-6, -2, 2, 6), gap=-110)
chips = ('<div class="z" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:22px">'
         + "".join(f'<span class="card" style="padding:12px 26px;border-radius:40px;font-size:32px;font-weight:700">{s}</span>' for s in SUBJ)
         + '</div>')
SLIDES = [R.single("ملازمنا المبسطة", fan + chips, "ملازم كل المواد<br>جاهزة",
                   "الثالث المهني، فرع صيانة الحاسوب، ومع كل ملزمة الأسئلة الوزارية.",
                   ask="اكتب اسم المادة في التعليقات، ونرسلها لك في الرسائل.", gap=26, title_size=68)]
if __name__ == "__main__":
    build(HERE, SLIDES)
