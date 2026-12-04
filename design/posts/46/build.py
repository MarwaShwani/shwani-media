"""Post 46 (Mon 14 Dec 12:30): carousel «مشروع التخرج 4: كيف تصمّم عرض المناقشة», 7 slides. Sage row (46-48).
Keeps the promise of post 40. The sample slide is invented (said on screen)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("sage", 7)
S = "مشروع التخرج · الحلقة 4"

def mock(title, lines, chart=True, w=936, h=470):
    bars = "".join(f'<div style="width:70px;height:{v}px;border-radius:10px 10px 0 0;background:{c}"></div>' for v, c in [(90, SG), (150, TL), (210, TE)])
    return (f'<div class="z" style="width:{w}px;height:{h}px;border-radius:26px;background:#FBF7EF;color:{DK};padding:40px 48px;display:flex;flex-direction:column;box-shadow:0 22px 44px rgba(0,0,0,.18)">'
            f'<div style="font-size:40px;font-weight:800">{title}</div>'
            f'<div style="display:flex;gap:40px;align-items:flex-end;margin-top:30px;flex-grow:1">'
            f'<div style="flex-grow:1;display:flex;flex-direction:column;gap:18px;font-size:30px;line-height:1.4">' + "".join(f'<div>• {l}</div>' for l in lines) + '</div>'
            + (f'<div style="display:flex;gap:16px;align-items:flex-end;border-bottom:4px solid {DK};padding:0 10px">{bars}</div>' if chart else "")
            + '</div></div>')

order = ('<div class="z" style="display:flex;flex-wrap:wrap;gap:14px">'
         + "".join(f'<span class="card" style="padding:14px 26px;border-radius:40px;font-size:32px;font-weight:700">{k}. {t}</span>'
                   for k, t in enumerate(["المشكلة", "الهدف", "الطريقة", "النتائج", "الخلاصة"], 1)) + '</div>')
SLIDES = [
    R.cover(S, "كيف تصمّم<br>عرض المناقشة؟", mock("النتائج", ["وقت الانتظار قلّ إلى النصف", "رضا المراجعين 4 من 5"]),
            "عرضك ليس بحثك على الشاشة. خمس قواعد تجعل اللجنة تتابعك. الشريحة مثال من الخيال."),
    R.lesson(2, S, 1, "فكرة واحدة لكل شريحة", "عنوان الشريحة جملة تقول الفكرة، لا كلمة واحدة مثل «النتائج».",
             example="«المواعيد الإلكترونية قلّلت الانتظار إلى النصف»", example_label="عنوان أقوى"),
    R.lesson(3, S, 2, "رتّبها كقصة", "اللجنة تفهم أسرع إذا مشى العرض بهذا الترتيب:", visual=order),
    R.lesson(4, S, 3, "صورة بدل فقرة", "مخطط أو صورة أو جدول صغير، وتحته ثلاث نقاط على الأكثر. الشرح تقوله أنت.",
             visual=mock("قبل وبعد", ["قبل: 40 دقيقة", "بعد: 20 دقيقة"], h=380)),
    R.lesson(5, S, 4, "خط يُقرأ من آخر القاعة", "لا يقل النص عن 24 نقطة، والعناوين أكبر. ولون واحد للتأكيد فقط.",
             example="جرّبه: اعرض الشريحة وابتعد خمس خطوات. إذا لم تقرأها، كبّر الخط.", example_label="اختبار سريع"),
    R.lesson(6, S, 5, "تدرّب بالساعة", "اعرف كم دقيقة عندك، واحسب نحو دقيقة لكل شريحة، ثم تدرّب بصوت عالٍ مرتين على الأقل.",
             example="عشر دقائق ≈ عشر شرائح، غير الغلاف والشكر.", example_label="مثال"),
    R.closing("الحلقة القادمة", "عرضك جاهز", "فكرة لكل شريحة، وقصة مرتّبة، وصور بدل الفقرات، وخط كبير، وتدريب بالوقت.",
              next_ep=("الحلقة 5", "أسئلة لجنة المناقشة، وكيف تجيب"),
              save="نصمّم شرائح عرضك من محتواك أنت: اكتب «عرض» في التعليقات. واحفظ المنشور لطالب في سنته الأخيرة."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
