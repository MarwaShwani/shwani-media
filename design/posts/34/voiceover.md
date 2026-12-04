# التعليق الصوتي: ريل «سيرتك في دقيقة · الحلقة 3» (المنشور 34)

يُولَّد في Google AI Studio (صفحة generate-speech، Gemini TTS). الصوت: **Sola**.
تعليمات الأسلوب (Style): `Read in Arabic, warm, calm and confident, at a natural, unhurried pace.`
بين الجمل `<long pause> <long pause>`.

الأخذة: `vo-src/take-sola.wav`.

النص كما يُلصق (مشكول، والوقفات بالسكون):

```
أَوَّلُ سِيرَةٍ لَكْ، وَخانَةُ الخِبْرَةِ فارِغَةْ. ماذا تَكْتُبُ فِيها؟ <long pause> <long pause>
أَوَّلاً: مَشْرُوعُ تَخَرُّجِكَ خِبْرَةْ. <long pause> <long pause>
اكْتُبْ ماذا صَنَعْتْ، وَمَنِ اسْتَعْمَلَهْ. <long pause> <long pause>
ثانِياً: التَّدْرِيبُ وَالتَّطَوُّعْ. <long pause> <long pause>
حَتّى الأَيّامُ القَلِيلَةُ تُحْسَبْ. <long pause> <long pause>
ثالِثاً: مَهاراتُكَ بِأَسْمائِها. <long pause> <long pause>
سَمِّ البَرامِجَ وَاللُّغاتْ، لا تَكْتُبْ: أُجِيدُ الحاسُوبْ. <long pause> <long pause>
سِيرَتُكَ الأُولى: مَشْرُوعُ التَّخَرُّجْ، وَالتَّدْرِيبُ وَالتَّطَوُّعْ، وَالمَهاراتُ بِأَسْمائِها. <long pause> <long pause>
احْفَظْهُ، وَأَرْسِلْهُ لِخِرِّيجٍ جَدِيدْ.
```

التركيب:

```
python3 vo.py 34 posts/34/vo-src/take-sola.wav
python3 posts/34/build.py
```

يُنشر بملف `reel-vo.mp4` (مرفوع باسم `reel.mp4`).
