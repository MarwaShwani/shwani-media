# ريل الراب «شواني» (ترند اللهجة)
1. `python3 audio.py` يركّب الأصوات من `vo-src/` على إيقاع 84 نبضة ويؤلف الموسيقى ← `rap-mix.wav` و`timing.json`.
2. `audio.py` يكتب `data.js` أيضاً (التوقيت وحركة الفم)، و`python3 check.py` يفحص مستوى كل كلمة وفرقها عن الموسيقى.
3. `node shoot.js range <n> 4 <dir>` يصوّر الإطارات من `film.html`، ثم ffmpeg.
الأصوات: ElevenLabs v4، صاحب المحل Abo Al-Ror `RQPiaJ6zg8nABMbn4zn1`، موظف شواني Ahmed Muhammed `KvjjUiySdVuOZkGn7UQF`.
«شْواني» بسكون الشين دائماً: تُكتب للمولّد `/ʃwaːni/`. توقيت المولّد يتأخر عن أول حرف بعد السكتة، والسكربت يرجع لبداية الصوت الحقيقية.
نسخة جيميناي القصيرة (45 ث): `python3 audio.py g` ثم `bash render.sh g out.mp4`، والأصلية (70 ث) بدون `g`.
نسخة الراب السوراني (49 ث، 78 نبضة): `python3 audio.py k` ثم `bash render.sh k out.mp4` وغلافها `node cover.js out.png k`. Alexandria ناقصها ێ ۆ ڕ ڵ ە، و`kufont.py` يضيفها من رسم الخط نفسه ← `fonts/shwani-kurdish-700.woff`. النص الكردي يُكتب للمولّد بحروفه مع `[strong Kurdish Sorani accent]`، وScribe يتعرّف عليه (ckb).
نسخة الترند: `python3 audio_trend.py t` (عراقي) و`kt` (سوراني) ثم `bash render.sh t|kt out.mp4`. الراب مُغنّى على لحن خاص بنا بفا صغير (WORLD: نغمة ثابتة وطبقة أوكتاف أوطأ)، 74.44 نبضة، والختام ببيت الراب بدون هتاف. يحتاج `pyworld` و`praat-parselmouth`.
الريل الثالث «عربي لو كوردي؟» (36.6 ث): `python3 audio_mix3.py` يقطع مزيجي النسختين الطويلتين على حدود البار ← `rap-mix-m.wav` و`segs-m.json`، ثم `node shoot3.js range <w> 4 <dir>` والغلاف `node shoot3.js cover out.png`.
الريل الثالث المعتمد فكرته «الإنگليزي سهل، صح؟» (46.3 ث): `python3 vo_en.py <مجلد Kokoro>` ثم `python3 audio_en.py` ثم `bash render.sh en out.mp4`، والغلاف `node cover_en.js out.png`.
نسخة صوت Google AI Studio (صوت Enzo): `python3 gem_en.py vo-src/gemini-take.mp3` بعد vo_en.py، ثم `python3 audio_en.py` ثم `bash render.sh en out.mp4`.
