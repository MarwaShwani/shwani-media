# التعليق الصوتي: ريل «من أعمالنا: فيلم هوية «المنار»» (المنشور 43)

يُولَّد في Google AI Studio (صفحة generate-speech، Gemini TTS). الصوت: **Bodi**.
تعليمات الأسلوب (Style): `Read in Arabic, warm, calm and confident, at a natural, unhurried pace.`
بين الجمل `<long pause> <long pause>`.

الأخذة: `vo-src/take-bodi.wav`.

النص كما يُلصق (مشكول، والوقفات بالسكون):

```
مَحَلُّ مُجَوْهَراتٍ جَدِيدْ. أَيْنَ يَرى الزَّبُونُ اسْمَهْ؟ <long pause> <long pause>
في كُلِّ مَكانْ. <long pause> <long pause>
في الشّارِعْ، <long pause> <long pause>
في يَدِ الزَّبُونْ، <long pause> <long pause>
في الأَوْراقْ، <long pause> <long pause>
وَفي الهَدِيَّةِ نَفْسِها. <long pause> <long pause>
أَوَّلُ ثَلاثِ قِطَعٍ لِمَحَلِّكْ: الشِّعارْ، وَالواجِهَةْ، وَالكِيسْ. <long pause> <long pause>
احْفَظْهُ قَبْلَ أَنْ تَفْتَحَ مَحَلَّكْ، وَأَرْسِلْهُ لِصاحِبِ مَحَلٍّ جَدِيدْ.
```

التركيب:

```
python3 vo.py 43 posts/43/vo-src/take-bodi.wav
python3 posts/43/build.py
```

يُنشر بملف `reel-vo.mp4` (مرفوع باسم `reel.mp4`).
