# التعليق الصوتي: ريل «قبل وبعد · الحلقة 3» (المنشور 31)

يُولَّد في Google AI Studio (صفحة generate-speech، Gemini TTS). الصوت: **Cleo**.
تعليمات الأسلوب (Style): `Read in Arabic, warm, calm and confident, at a natural, unhurried pace.`
بين الجمل `<long pause> <long pause>`.

الأخذة: `vo-src/take-cleo.wav`.

النص كما يُلصق (مشكول، والوقفات بالسكون):

```
نَفْسُ الدَّرْسِ في صَفْحَتَيْنْ. أَيُّهُما تَفْهَمُها أَسْرَعْ؟ <long pause> <long pause>
الثّانِيَةْ، لِأَنَّها مُرَتَّبَةْ. <long pause> <long pause>
نَفْسُ الدَّرْسْ، قَبْلُ وَبَعْدْ. <long pause> <long pause>
أَوَّلاً: عُنْوانٌ يَقُولُ لَكَ ما في الدَّرْسْ. <long pause> <long pause>
ثانِياً: القانُونُ وَحْدَهُ في مُرَبَّعْ. <long pause> <long pause>
ثالِثاً: لَوْنٌ لِكُلِّ رَمْزْ، وَمَعْناهُ بِجانِبِهْ. <long pause> <long pause>
صَفْحَةٌ تُفْهَمُ بِسُرْعَةْ: عُنْوانٌ واضِحْ، وَقانُونٌ في مُرَبَّعْ، وَلَوْنٌ لِكُلِّ رَمْزْ. <long pause> <long pause>
احْفَظْهُ، وَأَرْسِلْهُ لِزَمِيلِكَ في الصَّفّْ.
```

التركيب:

```
python3 vo.py 31 posts/31/vo-src/take-cleo.wav
python3 posts/31/build.py
```

يُنشر بملف `reel-vo.mp4` (مرفوع باسم `reel.mp4`).
