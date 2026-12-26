# Hear it: the key word sounds

Each key word on a lesson's "Let's learn" slide and in the Support tab has a sound button for English and one for Arabic (Tim, 25 Dec 2026).

- `lessons/player/hearit.js` draws the buttons and plays the sound.
- `lessons/player/wordcards/audio/*.mp3` are the sounds (24 kHz, one channel, 48 kbps).
- `lessons/player/wordcards/audio.json` says which file goes with which word. A word that is not in it gets no button.

## The voices
- English: Kokoro 82M, voice `af_heart` (woman), speed 0.9 to 0.95, played at 0.75 (hearit.js). Free, Apache 2.0.
- Arabic: Supertonic 3, voice number 5 (man), made at speed 0.9 and then slowed to 0.75 with ffmpeg `rubberband=tempo=0.75:formant=preserved`, so the pitch stays the same (Tim, 25 Dec). Making it slow in the voice itself (speed 0.675) was clearly worse. Free, OpenRAIL-M.
- Both run on the computer that makes the files. No text goes to a voice service.

## A new key word
1. Make the English sound from the plain word, with no full stop at the end (a full stop adds a stray sound).
2. Add the Arabic word to `arabic_spoken.json` with its vowel marks, and make the sound from that spelling. When it is unclear, try again with a final ة written ه, or with no vowel marks, and keep the clearest.
3. Trim the silence, set the loudness to -18 LUFS, and save as `en-<id>.mp3` and `ar-<id>.mp3`. The id is the English word in lower case with hyphens. Two Arabic words for one English word: `ar-<id>-2.mp3`.
4. Add both words to `audio.json`. A key word with no Arabic yet: add it to `lessons/_kit/wordbank_more.json`, then run `add_arabic.py`, which puts it in the lessons.
5. Listen to both. An Arabic speaker checks the Arabic.

Test: `node lessons/_kit/handoff/team/tests/hearit_test.js` (every key word on every Let's learn slide has its two sounds, and every sound is used).

## Word problems
Two buttons on a word problem, English and Arabic (Tim, 26 Dec 2026). English is the computer's own voice. Arabic is a saved recording, and the words show under the problem.
- `lessons/player/wordproblem.js` draws the buttons (title bar of the slide; PDF view: beside the whole page, or in a bar under a magnified problem; `dock()` keeps that room free so nothing is covered).
- `problems_ar.json` holds the Arabic, by the exact English. Change the English of a problem and its Arabic is gone until you write the new words here.
- `problems.py` makes the sounds and the lessons' files. Then `publish.py --write` and `problems_test.js`.
- No Arabic reader checks it (Tim). So: keep the Arabic simple, then have it translated back to English by someone who has not seen the English, and compare every number and the question.
