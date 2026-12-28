# Changelog

All notable changes to Five Letters are recorded here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [1.5.0] - 2026-12-29

### Added
- Press and hold the Hint button to place a letter she hasn't tried in any guess yet, in its right spot. A tap still places a yellow letter.
- The Hint button darkens while it's held and the phone gives a short buzz when the new letter appears.
- How to play explains the press-and-hold hint.

## [1.4.0] - 2026-12-19

### Added
- Close button on the win and "Good try!" screens, so the finished board can be shown off.
- "Solved in 3!" style label above the board after a win, with a reminder to tap New word.
- Dark mode switch in Settings.
- Easy / Normal word choice in Settings. Easy uses about 690 everyday words and starts from the next new word.
- Version number at the bottom of Settings.
- Source files, build script, README and this changelog.

### Changed
- Letters placed by the Hint button now use the same dashed outline as other hint letters.
- Unused keyboard keys are lighter in dark mode so they stand out from grey letters.
- The service worker cache name now follows the version number, so phones pick up each new version.

## [1.3.0] - 2026-12-18

Not released on its own. These changes first went live with 1.4.0.

### Added
- Hint button that places one yellow letter from an earlier guess in its right spot in the next row. It never reveals a new letter.
- Labelled Help button on the game screen.

### Changed
- How to play no longer opens by itself on first launch.
- Messages pop up near the keyboard so they don't cover guesses.
- Layout fits smaller phone screens better.

## [1.2.0] - 2026-12-17

### Added
- Letter hints: letters already found in the right spot show in the next row with a dashed outline.
- Letter hints switch in Settings (on by default).

## [1.1.0] - 2026-12-17

### Added
- Two family words as possible answers.
- A 13 February surprise for the first two words of the day.

## [1.0.0] - 2026-12-17

### Added
- Unlimited five-letter word games with six guesses each.
- Large-print tiles and keyboard using the Atkinson Hyperlegible typeface.
- High-contrast green, yellow and grey tiles, plus a colour-blind option (orange and blue).
- About 1,400 everyday answer words with Australian spellings, and about 12,600 allowed guesses.
- No repeated answers until the whole list has been played.
- Scores: played, won and in a row.
- Saves the current game and works offline once added to the home screen.

[1.5.0]: https://github.com/jamestappenden/five-letters/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/jamestappenden/five-letters/compare/v1.2.0...v1.4.0
[1.2.0]: https://github.com/jamestappenden/five-letters/releases/tag/v1.2.0
