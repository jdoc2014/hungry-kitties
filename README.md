# Hungry Kitties

A touch puzzle game for kids. Slide each block into the cat of the same color. No ads, timers or lives.

On an iPad, open the game's web page in Safari, tap Share, then Add to Home Screen. Open it once online and it then plays without internet.

- `index.html` is the whole game. `sw.js` keeps it available offline.
- 100 puzzles on a 6 by 6 board, climbing evenly from 3 slides to 12. Keep existing puzzles in place when adding more, because saved progress refers to them by number.
- `tools/gen.cpp` and `tools/pick.py` make new puzzles. `tools/check.cjs` tests the game and `tools/sound.cjs` its sound and hint button.

## Cat sounds

The meows are trimmed, pitch-shifted CC0 (public domain) recordings from Freesound, by way of the ESC-50 collection:
Cat Wants Food by Oneirophile (120160), 02 Cat Miauing by aminut (177614), cat meow and cat meow II by tuberatanka (110011, 110010),
Cat meowing x5 by peridactyloptrix (214759). `tools/meows.py` shows the exact cuts.
