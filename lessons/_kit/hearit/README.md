# Hear it: the key word sounds

Each key word on a lesson's "Let's learn" slide and in the Support tab has a sound button for English and one for Arabic (Tim, 25 Dec 2026).

- `lessons/player/hearit.js` draws the buttons and plays the sound.
- `lessons/player/wordcards/audio/*.mp3` are the sounds (24 kHz, one channel, 48 kbps).
- `lessons/player/wordcards/audio.json` says which file goes with which word. A word that is not in it gets no button.

## The voices
- English: Kokoro 82M, voice `af_heart` (woman), speed 0.9 to 0.95. Free, Apache 2.0.
- Arabic: Supertonic 3, voice number 5 (man), speed 0.675. That is 0.75 of the sample Tim picked, slowed by the voice itself, so the pitch stays the same. Free, OpenRAIL-M.
- Both run on the computer that makes the files. No text goes to a voice service.

## A new key word
1. Make the English sound from the plain word, with no full stop at the end (a full stop adds a stray sound).
2. Add the Arabic word to `arabic_spoken.json` with its vowel marks, and make the sound from that spelling.
3. Trim the silence, set the loudness to -18 LUFS, and save as `en-<id>.mp3` and `ar-<id>.mp3`. The id is the English word in lower case with hyphens. Two Arabic words for one English word: `ar-<id>-2.mp3`.
4. Add both words to `audio.json`.
5. Listen to both. An Arabic speaker checks the Arabic.

Test: `node lessons/_kit/handoff/team/tests/hearit_test.js` (every key word on every Let's learn slide has its two sounds, and every sound is used).
