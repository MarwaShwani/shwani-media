# ريل الراب «شواني» (ترند اللهجة)
1. `python3 audio.py` يركّب الأصوات من `vo-src/` على إيقاع 84 نبضة ويؤلف الموسيقى ← `rap-mix.wav` و`timing.json`.
2. `audio.py` يكتب `data.js` أيضاً (التوقيت وحركة الفم)، و`python3 check.py` يفحص مستوى كل كلمة وفرقها عن الموسيقى.
3. `node shoot.js range <n> 4 <dir>` يصوّر الإطارات من `film.html`، ثم ffmpeg.
الأصوات: ElevenLabs v4، صاحب المحل Abo Al-Ror `RQPiaJ6zg8nABMbn4zn1`، موظف شواني Ahmed Muhammed `KvjjUiySdVuOZkGn7UQF`.
«شْواني» بسكون الشين دائماً: تُكتب للمولّد `/ʃwaːni/`. توقيت المولّد يتأخر عن أول حرف بعد السكتة، والسكربت يرجع لبداية الصوت الحقيقية.
نسخة جيميناي القصيرة (45 ث): `python3 audio.py g` ثم `bash render.sh g out.mp4`، والأصلية (70 ث) بدون `g`.
