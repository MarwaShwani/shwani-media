"""Extra IT post (Marwa, 20 Dec 2026: «one more post so the row is one colour»): sage, index 138, completes row 136-138
(21 Dec IT4 + IT5 sage). Scheduled 22 Dec 10:00 in the IT1 slot. No stories (the daily task keeps its own).
Output: posts/2026-12-22-it-0-disk-full/."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itk import *  # noqa
from kit2 import build as _b

S = "نصيحة تقنية"
HOW = "هكذا نتعامل معها في SHWANI COMPANY"


def tag(t, bg):
    return (f'<span style="position:absolute;left:30px;top:-24px;background:{bg};color:{DK};border-radius:30px;'
            f'padding:8px 26px;font-size:28px;font-weight:800">{t}</span>')


def rows3(label, label_bg, items, fg_line="rgba(32,33,38,.12)"):
    def r(t, n):
        return (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-top:2px solid {fg_line};'
                f'font-size:32px;font-weight:700"><span>{t}</span><span style="color:{TE};font-weight:800">{n}</span></div>')
    return ('<div class="card z" style="position:relative;padding:48px 38px 20px">' + tag(label, label_bg) + "".join(r(t, n) for t, n in items) + '</div>')


R = row("sage", 6)
SLIDES = [
    R.cover(S, "القرص C ممتلئ<br>والحاسوب بطيء؟", rows3("ابدأ من هنا", RO, [("افتح", L("Settings")), ("ثم", L("System › Storage")), ("واختر", L("Cleanup recommendations"))]),
            "ويندوز نفسه يدلّك على ما يمكن حذفه بأمان.", size=66),
    R.lesson(2, S, 1, "اعرف ما يأخذ المساحة", f"افتح {L('Settings › System › Storage')}. ستجد المساحة مقسّمة: التطبيقات، والملفات المؤقتة، والمستندات، وغيرها. ابدأ بالأكبر.",
             example=L("Settings › System › Storage"), example_label="المسار في ويندوز 11"),
    R.lesson(3, S, 2, "نظّف بتوصيات ويندوز", f"اضغط {L('Cleanup recommendations')}: يقترح ويندوز ملفات مؤقتة وملفات كبيرة وتطبيقات لا تستعملها. راجع القائمة قبل الحذف، ولا تحذف ما لا تعرفه."),
    R.lesson(4, S, 3, "التنزيلات وسلة المحذوفات", f"مجلد التنزيلات ({L('Downloads')}) يمتلئ بملفات نزّلتها مرة ونسيتها. انقل المهم منها، واحذف الباقي، ثم أفرغ سلة المحذوفات، فالملفات فيها ما زالت تأخذ مساحة."),
    R.lesson(5, S, 4, "فعّل مستشعر التخزين", f"شغّل {L('Storage Sense')} من الصفحة نفسها، فيحذف الملفات المؤقتة ويفرغ السلة تلقائياً كل مدة تختارها. واترك دائماً جزءاً من القرص فارغاً ليعمل الجهاز براحة."),
    R.closing(S, HOW, "نفعّل مستشعر التخزين في أجهزة الفريق، وننقل الملفات الكبيرة إلى التخزين السحابي أو قرص خارجي بدل تكديسها على القرص C.",
              next_ep=("كم بقي فارغاً في قرصك؟", "اكتب «مساحة» في التعليقات، أو راسلنا."),
              save="احفظ المنشور، وأرسله لمن يشتكي من بطء حاسوبه.", title_size=64),
]
CAPTION = """القرص C ممتلئ والحاسوب بطيء؟

ويندوز نفسه يدلّك على ما يمكن حذفه بأمان.

1. اعرف ما يأخذ المساحة: Settings › System › Storage، وابدأ بالأكبر.
2. نظّف بتوصيات ويندوز: Cleanup recommendations يقترح ملفات مؤقتة وملفات كبيرة وتطبيقات لا تستعملها. راجع القائمة قبل الحذف.
3. التنزيلات وسلة المحذوفات: انقل المهم من Downloads واحذف الباقي، ثم أفرغ السلة، فملفاتها ما زالت تأخذ مساحة.
4. فعّل Storage Sense ليحذف الملفات المؤقتة ويفرغ السلة تلقائياً، واترك دائماً جزءاً من القرص فارغاً.

هكذا نتعامل معها في SHWANI COMPANY: نفعّل مستشعر التخزين في أجهزة الفريق، وننقل الملفات الكبيرة إلى التخزين السحابي أو قرص خارجي بدل تكديسها على القرص C.
كم بقي فارغاً في قرصك؟ اكتب «مساحة» في التعليقات، أو راسلنا.

المصدر: دعم Microsoft، «Free up drive space in Windows».

#نصائح_تقنية #ويندوز #الحاسوب #بطء_الحاسوب #العراق"""

if __name__ == "__main__":
    here = os.path.join(IT, "out", "2026-12-22-row")
    os.makedirs(here, exist_ok=True)
    _b(here, SLIDES, CAPTION)
    dest = os.path.join(REPO, "posts", "2026-12-22-it-0-disk-full")
    os.makedirs(dest, exist_ok=True)
    for i in range(1, len(SLIDES) + 1):
        shutil.copy(os.path.join(here, f"slide-{i}.png"), dest)
    print("copied to", dest)
