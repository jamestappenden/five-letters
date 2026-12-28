# Five Letters

A large-print, unlimited five-letter word game, made for Mum's phone.

Play it at **https://jamestappenden.github.io/five-letters/**

## Features

- Unlimited games: tap **New word** any time
- Big, high-contrast tiles and keys in the Atkinson Hyperlegible typeface, designed for low vision
- Dark mode and a colour-blind option (orange and blue)
- Easy or Normal words
- Letter hints and a Hint button for when you're stuck (press and hold it for a brand-new letter)
- Scores for games played, won and in a row
- Works offline and installs to the home screen like an app

## Install on a phone

1. Open the link above in Chrome.
2. Tap the ⋮ menu, then **Add to Home screen** or **Install app**.

## How it's built

The site is plain HTML, CSS and JavaScript with no frameworks. Everything the game needs, including the font and word lists, is inside `index.html`, so it works offline.

| Path | What it is |
| --- | --- |
| `index.html`, `sw.js`, `manifest.webmanifest`, `icon-*.png` | The live site, built from `src/`. Don't edit these by hand. |
| `src/template.html` | The game's page, styles and script |
| `src/lists.json` | Word lists: `answers`, `easy` and `valid` guesses |
| `src/build.py` | Builds the site files and holds the version number |

### Making a change

```sh
npm install
pip install -r requirements.txt
# edit src/template.html or src/lists.json
# bump VERSION in src/build.py and version in package.json
python3 src/build.py
```

Then add an entry to [CHANGELOG.md](CHANGELOG.md), commit, tag the release (for example `git tag v1.5.0`) and push with tags. GitHub Pages updates within a few minutes, and phones pick up the new version the next time the app opens with internet.

### Word lists

- **valid**: every five-letter word in [an-array-of-english-words](https://github.com/words/an-array-of-english-words), used to check guesses.
- **answers**: common words from that list, chosen with word-frequency data, with plurals, past tenses, names, brand names, slang and offensive words removed, then checked by hand. Australian spellings are preferred.
- **easy**: the most everyday words from the answers list.

## Credits

- [Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont/) by the Braille Institute, used under the SIL Open Font License, via [Fontsource](https://fontsource.org/)
- Word list from [an-array-of-english-words](https://github.com/words/an-array-of-english-words) (MIT)
- Word frequencies from [wordfreq](https://github.com/rspeer/wordfreq)

Inspired by Wordle. Not affiliated with The New York Times.
