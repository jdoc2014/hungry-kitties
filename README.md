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

- 20 levels, 5 words a puzzle, drawn from a list of 5 to 10 for each level, so replays bring other words. Words only run left to right or top to bottom.
- After finding a word, the child reads it and taps the matching picture. Sight words with no picture are checked by ear instead: the device says the word and the child taps it. Right first time earns 10 points and a star. There is only one pick: a wrong one earns nothing and puts the word back in the puzzle, and then it is worth 5. After two misses the voice reads the word. There is no hint button, on purpose.
- `LEVELS` in `words/index.html` holds the themes and words; a word followed by an emoji has a picture. Puzzles are made fresh each time. `tools/words.cjs` tests the game.
