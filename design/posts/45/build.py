"""Post 45 (Sun 13 Dec 21:00): carousel «5 أخطاء في موقع البورتفوليو», 7 slides. Charcoal row (with 43, 44).
The portfolio service launched 4 Dec. The phone screens are text-only screens of SHWANI's own portfolio site (no AI scene)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from wk import *  # noqa

R = row("charcoal", 7)
S = "موقع بورتفوليو"
cover = (f'<div class="z" style="display:flex;justify-content:center;gap:40px;height:600px;align-items:center">'
         f'{phone(P("g057"), 250, -5, 20)}{phone(P("g032"), 250, 5, 20)}</div>')

def bad_good(bad, good):
    return (f'<div class="z" style="display:flex;flex-direction:column;gap:18px">'
            f'<div class="card" style="padding:26px 34px;font-size:34px;line-height:1.5"><b style="color:{RO}">بدلاً من:</b> {bad}</div>'
            f'<div style="padding:26px 34px;font-size:34px;line-height:1.5;border-radius:34px;background:{MU};color:{DK}"><b>اجعلها:</b> {good}</div></div>')

SLIDES = [
    R.cover(S, "5 أخطاء تُضعف<br>موقع أعمالك", cover, "موقعك يُفتح مرة واحدة غالباً. هذه الأخطاء تجعل الزائر يغلقه بسرعة.", size=80),
    R.lesson(2, S, 1, "كل أعمالك بلا اختيار", "عشرون عملاً متوسطاً تخفي خمسة ممتازة.",
             visual=bad_good("كل ما صنعته منذ البداية", "أفضل 6 إلى 10 أعمال، وأحدثها أولاً")),
    R.lesson(3, S, 2, "صور بلا كلمة", "الزائر لا يعرف ماذا ترى في الصورة.",
             visual=bad_good("صورة وحدها", "صورة وسطر: ماذا صنعت، ولمن، وما النتيجة")),
    R.lesson(4, S, 3, "لا يعرف ماذا تقدّم", "يعجبه عملك، ثم لا يعرف إن كنت تصنع له مثله.",
             visual=bad_good("أعمال فقط", "قسم قصير: خدماتك وطريقة عملك")),
    R.lesson(5, S, 4, "طريق التواصل مخفي", "إذا بحث عنه الزائر فقد تأخّر.",
             visual=bad_good("بريد في آخر صفحة بعيدة", "زر تواصل ظاهر في أول الموقع وآخره")),
    R.lesson(6, S, 5, "لا يُقرأ على الهاتف", "أغلب زوارك يفتحونه من رابط في البايو، على هاتف.",
             visual=bad_good("صور ضخمة وخط صغير", "صفحة تُقرأ بإصبع واحد، وتفتح بسرعة")),
    R.closing(S, "تريد موقعاً<br>بلا هذه الأخطاء؟", "اكتب «بورتفوليو» في التعليقات، ونرسل لك التفاصيل.",
              save="احفظ المنشور، وأرسله لمن يعرض أعماله."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
