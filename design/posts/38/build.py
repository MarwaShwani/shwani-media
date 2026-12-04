"""Post 38: carousel «ماذا نصنع: خدماتنا», 7 slides. Row 13, milky. Services from the project file; no price anywhere."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("milky", 7)
S = "خدماتنا"
SV = [("الهوية البصرية", "للشركات والمحلات والأفراد"), ("تصاميم الشركات", "مطبوعات ولافتات وهدايا"), ("المواقع الإلكترونية", "بأكثر من لغة"),
      ("السيرة الذاتية", "من هاتفك عبر تيليغرام"), ("البحوث والمشاريع", "تخطيط وتنسيق ومراجع")]
grid = ('<div class="z" style="display:flex;flex-direction:column;gap:14px">'
        + "".join(f'<div class="card" style="display:flex;align-items:center;gap:22px;padding:20px 30px">{R.num(k, 54)}'
                  f'<span style="font-size:34px;font-weight:800">{t}</span><span style="font-size:28px;opacity:.7;margin-right:auto">{s}</span></div>'
                  for k, (t, s) in enumerate(SV, 1)) + '</div>')
SLIDES = [
    R.cover(S, "ماذا نصنع لك؟", grid, "تصميم خاص بك من الصفر، لا نسخة مكرّرة.", size=84),
    R.points(2, S, "الهوية البصرية", [("الشعار ونسخه", "ملوّن، وبلون واحد، وصغير لصورة الحساب."),
                                        ("الألوان والخطوط", "تُختار لتشبه مشروعك."),
                                        ("دليل الهوية", "يحفظ هويتك واحدة في كل مكان.")],
             intro="للشركات والمؤسسات، وهوية شخصية للأفراد."),
    R.points(3, S, "تصاميم الشركات", [("الأوراق الرسمية", "بطاقة العمل، والورق الرسمي، والظرف، والملف."),
                                        ("المطبوعات واللافتات", "فلاير، وبروشور، ورول أب، وملف تعريفي."),
                                        ("الهدايا المطبوعة", "دفاتر، وأقلام، وأكواب، وتيشيرتات.")]),
    R.points(4, S, "المواقع الإلكترونية", [("للأفراد والمحلات والشركات", "موقع يعرّف بك وبما تبيعه."),
                                            ("جديد: موقع بورتفوليو", "يجمع أعمالك في رابط واحد."),
                                            ("بأكثر من لغة", "عربي وإنجليزي، أو ما يحتاجه زبائنك."),
                                            ("يعمل على الهاتف أولاً", "لأن أكثر زبائنك يفتحونه من هواتفهم.")]),
    R.points(5, S, "السيرة الذاتية", [("من هاتفك", "بوت في تيليغرام يسألك ويكتب سيرتك."),
                                        ("مع خطاب التغطية", "للوظيفة التي تتقدّم لها.")],
             intro='ابحث في تيليغرام عن: <span class="ltr" style="font-weight:700">Sira_Thatiya_CV_bot</span>'),
    R.points(6, S, "البحوث والمشاريع", [("التخطيط والتنسيق", "من المقترح إلى العرض."),
                                          ("المراجع والعرض", "مراجع مرتّبة، وعرض للمناقشة.")],
             intro="نساعدك، ولا نكتب البحث بدلاً منك."),
    R.closing(S, "عندك فكرة أخرى؟", "أخبرنا بما تحتاجه في رسالة.",
              visual=spacer(30) + '<div class="card z ltr" style="padding:26px 34px;font-size:36px;font-weight:700;text-align:center">shwanicompany@gmail.com</div>',
              save="نراجع إمكانية تنفيذه ونتواصل معك. احفظ المنشور، وأرسله لمن يحتاج واحدة منها."),
]
if __name__ == "__main__":
    build(HERE, SLIDES)
