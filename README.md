# Hungry Kitties

A touch puzzle game for kids. Slide each block into the cat of the same color. No ads, timers or lives.

On an iPad, open the game's web page in Safari, tap Share, then Add to Home Screen. Open it once online and it then plays without internet.

- `index.html` is the whole game. `sw.js` keeps it available offline.
- 300 puzzles. 1 to 100 are on a 6 by 6 board and climb from 3 slides to 12; 101 to 200 are 7 by 7, climb from 10 to 16 and add a turquoise kitty; 201 to 300 climb from 15 to 20 in ten new places (`PLACES3`). Keep existing puzzles in place when adding more, because saved progress refers to them by number.
- Each square of a block carries one fruit or vegetable in the block's color (`FRUIT` on odd puzzles, `VEG` on even ones); the cat eats them one by one.
- Silly bits: burps (`burp`), surprise visitors (`SURPRISE`) and win dances (`DANCES`).
- The scenery and the side cats' outfits change every ten puzzles (`PLACES` and `WEAR` in `index.html`).
- `tools/gen.cpp` and `tools/pick.py` make new puzzles. `tools/check.cjs` tests the game and `tools/sound.cjs` its sound and `tools/hint.cjs` the hint button.

## Cat sounds

The meows are trimmed, pitch-shifted CC0 (public domain) recordings from Freesound, by way of the ESC-50 collection:
Cat Wants Food by Oneirophile (120160), 02 Cat Miauing by aminut (177614), cat meow and cat meow II by tuberatanka (110011, 110010),
Cat meowing x5 by peridactyloptrix (214759), MAD CAT ! by temawas (133047). `tools/meows.py` shows the exact cuts.

## Word Hunt

`words/` is a second game: a word search for early readers, in a world of rainbows, unicorns and fairies.

- 100 puzzles in ten worlds, 500 words, each used once, from "cat" to end-of-first-grade words such as "because". Puzzles come in order; there is no skipping and no hint button, on purpose.
- Words run left to right or top to bottom and never share a letter.
- After finding a word, the child reads it and picks its picture out of three, or four once 50 puzzles are done (world 6). Wrong choices look like the word on purpose (cat, cap, car). A word with no picture is said aloud and picked from written words.
- One pick only. Right earns a star. Wrong earns none: the voice reads the word, the right card lights up and the game moves on. The word is back after two more puzzles (`WAIT`), in the fifth word's spot. With three or more misses the whole puzzle comes back after three more (`REDO`) instead.
- My words lists every word met, 15 to a page: green for right, red for missed. Tapping one asks it again.
- Stars buy things in the star store (`ITEMS`), and each finished world gives a prize.
- Works on iPads from iOS 12. Keep newer JavaScript such as `?.` and newer CSS such as `clamp()` out of `words/index.html`, and pictures to Unicode 11 or older.
- `words/words.js` holds the puzzles. `tools/words.cjs` tests the game and `tools/wordsold.cjs` imitates an old iPad.
- `words/voice.js` is the recorded voice, made by `tools/voice.py` with Kokoro 1.0 (Apache 2.0, voice af_heart, `kokoro-multi-lang-v1_0` from the sherpa-onnx releases) and checked with Whisper. Record new words with `ONLY="word word"` and add the lines to the file. This voice says boy, toy, soil, noise, win, chick and peck poorly, so those are not used.

## Screen sizes

Both games have one page for every device. Two rules at the end of each style block apply to phones only: upright with a width under 600, or on its side with a height under 500. Tablets never match them. `tools/phone.cjs` checks six kinds of phone and, given older copies of the pages, that no tablet layout moved.
