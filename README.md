# Hungry Kitties

A touch puzzle game for kids. Slide each block into the cat of the same color. No ads, timers or lives.

On an iPad, open the game's web page in Safari, tap Share, then Add to Home Screen. Open it once online and it then plays without internet.

- `index.html` is the whole game. `sw.js` keeps it available offline.
- 200 puzzles. 1 to 100 are on a 6 by 6 board and climb from 3 slides to 12; 101 to 200 are 7 by 7, climb from 10 to 16 and add a turquoise kitty. Keep existing puzzles in place when adding more, because saved progress refers to them by number.
- Each square of a block carries one fruit or vegetable in the block's color (`FRUIT` on odd puzzles, `VEG` on even ones); the cat eats them one by one.
- Silly bits: burps (`burp`), surprise visitors (`SURPRISE`) and win dances (`DANCES`).
- The scenery and the side cats' outfits change every ten puzzles (`PLACES` and `WEAR` in `index.html`).
- `tools/gen.cpp` and `tools/pick.py` make new puzzles. `tools/check.cjs` tests the game and `tools/sound.cjs` its sound and `tools/hint.cjs` the hint button.

## Cat sounds

The meows are trimmed, pitch-shifted CC0 (public domain) recordings from Freesound, by way of the ESC-50 collection:
Cat Wants Food by Oneirophile (120160), 02 Cat Miauing by aminut (177614), cat meow and cat meow II by tuberatanka (110011, 110010),
Cat meowing x5 by peridactyloptrix (214759), MAD CAT ! by temawas (133047). `tools/meows.py` shows the exact cuts.

## Word Hunt

`words/` is a second game: a themed word search for early readers, in a world of rainbows, unicorns and fairies. It opens at `words/` under the same web address.

- 20 levels, 5 words a puzzle, drawn from a list for each level, so replays bring other words. Words only run left to right or top to bottom.
- After finding a word, the child reads it and picks its picture: three choices, four from level 11. Sight words with no picture are said aloud and picked from written words.
- One pick only. Right first time earns a star. A wrong one earns none, the voice reads the word, and the word goes back in the puzzle; it also comes back in a later one until it is read first time. There is no hint button, on purpose.
- Stars are spent in the star store (`ITEMS`): pictures, moving things for the background, outfits and new friends.
- `LEVELS` in `words/index.html` holds the themes and words; a word followed by an emoji has a picture. `tools/words.cjs` tests the game.
- `words/voice.js` is the recorded reading voice. After adding words, make it again with `tools/voice.py`. It was made with Kokoro (Apache 2.0, voice af_sarah, `kokoro-int8-en-v0_19` from the sherpa-onnx releases, with `sherpa-onnx==1.12.26`) and each clip was checked with Whisper.
