"""Post 34: reel «سيرتك في دقيقة 3: سيرتك الأولى بلا خبرة». Row 12, slate.

A first CV with an empty «الخبرة» section; three things fill it, one per round, each sliding into the page:
the graduation project, training or volunteering, and skills named by name. Examples invented (said on screen).
Voice: Sola, as reel 22."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, DESIGN)
from reelkit import *  # noqa
from kit2 import row

K = Kit("slate"); R = K.R
SERIES = "سيرتك في دقيقة · الحلقة 3"
INTRO = load_intro(HERE, 3.2)
(T1, T2, T3, T4, T5), DUR = timeline([INTRO, 8.0, 8.0, 8.0, 8.0])
DUR_DESIGN = DUR
ROUNDS = [
    ("1", "مشروع تخرجك", "مشروع التخرج: تطبيق لحجز مواعيد عيادة، جرّبه 30 مراجعاً.", "اكتب ماذا صنعت، ومن استعمله."),
    ("2", "التدريب والتطوع", "تطوّعتُ في معرض الكتاب: نظّمتُ دخول الزوار 5 أيام.", "حتى الأيام القليلة تُحسب."),
    ("3", "مهاراتك بأسمائها", '<span class="ltr">Excel · Photoshop</span>، والإنجليزية محادثة.', "سمِّ البرامج واللغات."),
]
VO_PLAN = [
    (0.0, "أولُ سيرةٍ لك، وخانةُ الخبرة فارغة. ماذا تكتبُ فيها؟", None),
    (T2 + .3, "أولاً: مشروعُ تخرّجك خبرة.", None),
    (T2 + 3.0, "اكتبْ ماذا صنعت، ومن استعمله.", None),
    (T3 + .3, "ثانياً: التدريبُ والتطوّع.", None),
    (T3 + 3.0, "حتى الأيامُ القليلةُ تُحسَب.", None),
    (T4 + .3, "ثالثاً: مهاراتُك بأسمائها.", None),
    (T4 + 3.0, "سمِّ البرامجَ واللغات، لا تكتبْ أُجيدُ الحاسوب.", None),
    (T5 + .3, "سيرتُك الأولى: مشروعُ التخرّج، والتدريبُ والتطوّع، والمهاراتُ بأسمائها.", None),
    (T5 + 3.6, "احفظْه، وأرسلْه لخرّيجٍ جديد.", T5 + 3.5),
]
VO = load_vo(HERE)
if VO:
    DUR = VO["dur"]
ICON_SET = ["doc", "case", "cap", "check", "pen", "clip"]
GREY = "rgba(32,33,38,.16)"


def bar(w, c=GREY, h=16):
    return f'<div style="width:{w}%;height:{h}px;border-radius:8px;background:{c};flex-shrink:0"></div>'


def cv(filled=0, slide_at=None):
    """The first CV: name, job wanted, and an «الخبرة» section that is empty (dashed) until lines slide in."""
    lines = ""
    for k in range(3):
        st = "" if k < filled else (anims(an("fromR", slide_at, .6)) if (k == filled and slide_at is not None) else "opacity:0;")
        lines += (f'<div style="display:flex;align-items:center;gap:14px;{st}"><span style="width:18px;height:18px;border-radius:9px;background:{TE};flex-shrink:0"></span>'
                  f'{bar(70 - 12 * k, DK, 18)}</div>')
    empty = (f'<div style="border:4px dashed {GREY};border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:16px;min-height:150px">{lines}</div>')
    rows = (f'<div style="font-size:52px;font-weight:800;line-height:1.2">سارة علي</div>'
            f'<div style="font-size:36px;font-weight:600;color:{SL}">خرّيجة حاسبات</div>'
            f'<div style="height:3px;background:{GREY};margin:8px 0"></div>'
            f'<div style="font-size:38px;font-weight:800;color:{TE}">الخبرة</div>{empty}'
            f'<div style="font-size:38px;font-weight:800;color:{TE};margin-top:6px">التعليم</div>{bar(80)}{bar(55)}')
    return K.card(f'<div style="display:flex;flex-direction:column;gap:14px">{rows}</div>', pad=44)


def scene1():
    body = (R.txt(None, "أول سيرة لك،", 330, 84)
            + R.txt(None, "وخانة الخبرة فارغة.", 450, 66, weight=700)
            + R.txt(None, "ماذا تكتب فيها؟", 560, 56, weight=700, color=CH)
            + f'<div style="position:absolute;left:190px;width:700px;top:690px">{cv()}</div>'
            + K.think(.2, INTRO - .8, top=1350))
    return R.scene(T1, T2, body, cue=None, leave="sOutUp")


def round_(t0, t1, k):
    n, title, example, rule = ROUNDS[k]
    ex = K.card(f'<div style="font-size:30px;font-weight:700;color:{TE};margin-bottom:8px">مثال من الخيال</div>'
                f'<div style="font-size:46px;font-weight:800;line-height:1.45">{example}</div>', pad=44, extra=f"border:6px solid {TE}")
    body = (K.step(t0 + .1, n, title, top=330)
            + R.el(t0 + 1.0, f'<div style="transform:scale(.78);transform-origin:top center">{cv(filled=k, slide_at=t0 + 3.0)}</div>', "fade", d=.5,
                   style="position:absolute;left:190px;width:700px;top:470px")
            + R.el(t0 + 2.6, ex, "fromR", d=.6, cue="drop", style="position:absolute;left:90px;width:900px;top:1010px")
            + R.el(t0 + 4.4, f'<span style="display:inline-block;background:{CH};color:{DK};border-radius:44px;padding:18px 40px;font-size:46px;font-weight:800">{rule}</span>',
                   "pop", d=.5, cue="pop", style="position:absolute;left:90px;width:900px;top:1370px;text-align:center"))
    return R.scene(t0, t1, body)


def scene_end():
    return R.scene(T5, None, K.end(T5, "سيرتك الأولى:", ["مشروع التخرج", "التدريب والتطوع", "المهارات بأسمائها"],
                                   "أرسله لخرّيج جديد", line="سارة علي اسم من الخيال."))


def cover():
    C = row("slate")
    vis = (f'<div class="z" style="display:flex;justify-content:center"><div style="width:600px;transform:rotate(-2deg)">{cv(filled=3)}</div></div>')
    return C.cover(SERIES, "سيرتك الأولى<br>بلا خبرة", vis, "3 أشياء تملأ بها خانة الخبرة.", swipe=False)


def build():
    body = (R.touches(ICON_SET, opacity=.08, seed=34) + K.chrome(SERIES) + scene1()
            + round_(T2, T3, 0) + round_(T3, T4, 1) + round_(T4, T5, 2) + scene_end())
    return K.page(body)


if __name__ == "__main__":
    html = build()
    reel_cover(HERE, cover())
    stills = [0.0, T2 + 3.0, T2 + 6.0, T3 + 6.0, T4 + 6.0, T5 + 4.5]
    R.render(HERE, html, DUR, stills=[RT(x) for x in stills], voice=VO["voice"] if VO else None)
