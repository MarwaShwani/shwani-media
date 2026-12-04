# التعليق الصوتي: ريل «خدمة جديدة: موقع بورتفوليو» (المنشور 43)

يُولَّد في Google AI Studio (صفحة generate-speech، Gemini TTS). الصوت: **Bodi**.
تعليمات الأسلوب (Style): `Read in Arabic, warm, calm and confident, at a natural, unhurried pace.`
بين الجمل `<long pause> <long pause>`.

الأخذة: `vo-src/take-bodi.wav`.

النص كما يُلصق (مشكول، والوقفات بالسكون):

```
أَعْمالُكَ مُتَفَرِّقَةٌ بَيْنَ الصُّوَرِ وَالمَلَفّاتْ. أَيْنَ يَراها زَبُونُكْ؟ <long pause> <long pause>
في رابِطٍ واحِدْ. <long pause> <long pause>
مَنْ أَنْتْ، <long pause> <long pause>
ماذا صَنَعْتْ، <long pause> <long pause>
ماذا تُقَدِّمْ، <long pause> <long pause>
وَكَيْفَ يَصِلُونَ إِلَيْكْ. <long pause> <long pause>
مَوْقِعُ بورتفوليو: أَعْمالُكْ، وَخَدَماتُكْ، وَطَرِيقُ التَّواصُلِ مَعَكْ. <long pause> <long pause>
احْفَظْهُ، وَأَرْسِلْهُ لِمَنْ يَعْرِضُ أَعْمالَهْ.
```

التركيب:

```
python3 vo.py 43 posts/43/vo-src/take-bodi.wav
python3 posts/43/build.py
```

يُنشر بملف `reel-vo.mp4` (مرفوع باسم `reel.mp4`).
