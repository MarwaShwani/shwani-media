"""Post 30: carousel «خدمة جديدة: موقع بورتفوليو لأعمالك», 7 slides. Row 10, terracotta.
Replaces the AlManar post (Marwa, 4 Dec: no more AlManar posts; new service launched: portfolio websites).
The example screens are SHWANI's own portfolio site (assets/portfolio/, phone screenshots 390x844). No price."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("terra", 7)
S = "خدمة جديدة"
P = lambda n: A("portfolio", n + ".png")


def phone(path, w=330, rot=0, top=0):
    h = int(w * 844 / 390)
    return (f'<div style="width:{w + 28}px;height:{h + 28}px;border-radius:52px;background:{DK};padding:14px;flex-shrink:0;'
            f'transform:rotate({rot}deg) translateY({top}px);box-shadow:0 28px 54px rgba(0,0,0,.30)">'
            f'<div style="width:100%;height:100%;border-radius:40px;background:{url(fit(path, w * 2, h * 2))} center/cover"></div></div>')


def one(path, w=330):
    return f'<div class="z" style="display:flex;justify-content:center">{phone(path, w)}</div>'


trio = (f'<div class="z" style="display:flex;justify-content:center;align-items:center;gap:0;height:640px">'
        f'<div style="margin-left:-60px">{phone(P("g066"), 250, -6, 30)}</div>'
        f'<div style="z-index:2;position:relative">{phone(P("g000"), 280)}</div>'
        f'<div style="margin-right:-60px">{phone(P("g052"), 250, 6, 30)}</div></div>')

SLIDES = [
    R.cover(S, "موقع بورتفوليو<br>لأعمالك", trio,
            "رابط واحد يجمع أعمالك، تضعه في البايو وترسله لكل زبون.", size=84),
    R.points(2, S, "لمن هذا الموقع؟", [
        ("المصمّم والمصوّر", "أعمالك بصورها الكاملة، لا مضغوطة في منشور."),
        ("المهندس والمعماري", "مشاريعك مرتّبة، لكل مشروع صفحته."),
        ("الخرّيج الباحث عن عمل", "رابط بجانب سيرتك يُري صاحب العمل ما صنعت."),
        ("صاحب العمل الحر", "مكان واحد يرسل إليه كل من يسأل عن أعمالك."),
    ]),
    R.visual(3, S, one(P("g000")), "صفحة أولى تعرّف بك", "من أنت وماذا تصنع، في ثوانٍ."),
    R.visual(4, S, one(P("g052")), "أعمالك مرتّبة", "كل عمل بصوره، وسطر يقول ماذا صنعت ولمن."),
    R.visual(5, S, one(P("g032")), "خدماتك وطريقة عملك", "يعرف الزائر ماذا تقدّم قبل أن يسألك."),
    R.visual(6, S, one(P("g066")), "وطريق للتواصل", "بريدك وحساباتك في آخر الصفحة، بلغة أو بلغتين."),
    R.closing(S, "تريد موقعاً<br>لأعمالك؟", "اكتب «بورتفوليو» في التعليقات، ونرسل لك التفاصيل.",
              save="الصور من موقع أعمالنا. احفظ المنشور، وأرسله لمن يعرض أعماله.",
              visual=spacer(40) + f'<div class="z" style="display:flex;justify-content:flex-start">{phone(P("g011"), 230, -5)}</div>'),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
