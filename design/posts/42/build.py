"""Post 42: single image «أيّ مادة نبسّطها بعدها؟». Row 14, teal. Asks students which subject should get the next free booklet."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from kit2 import *  # noqa

R = row("teal")
covers = [page_img(b, 1) for b in ("comp", "gram", "phys", "math")]
fan = R.sheets(covers, h=480, rot=(-6, -2, 2, 6), gap=-120)
SLIDES = [R.single("ملازمنا المجانية", fan, "أيّ مادة<br>نبسّطها بعدها؟",
                   "بسّطنا أربع مواد للثالث المهني، وكلها مجاناً. المادة التي تطلبونها أكثر، نبدأ بها.",
                   ask="اكتب اسم المادة والفرع في التعليقات.")]
if __name__ == "__main__":
    build(HERE, SLIDES)
