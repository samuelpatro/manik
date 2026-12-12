# HRA by MNK - Solver

Solving the Slovak online puzzle adventure game ("psychodventura") at [manik.sk/hra](https://manik.sk/hra/).

The game has 20+ levels. Each level requires solving puzzles (steganography, cryptography, ciphers, image analysis, external research) to find URLs and credentials to progress.

## Progress

- **Levels 1-20:** Solved (except Level 9, whose URL was never found; Level 10 `/kopec/` is public, so the game continues without it)
- **Level 21:** In progress (`/sekierska_kuchyna/`)

## Structure

- `CLAUDE.md` - Project instructions and solving guidelines
- `GAME_PROGRESS.md` - Detailed solutions and current status
- `levels/01/` - `levels/21/` - Per-level analysis, downloaded files, and README docs
- `levels/19b/` - Real Level 19 (`/9HUo1-PwZ1/`); `levels/19/` holds the fake one
- `levels/09/` - Notes on the missing Level 9 (its old files are copies of Level 20)

## Techniques Used

- Image analysis (hidden text, EXIF, appended data, steganography)
- Encoding/decoding (Base64, hex, ASCII, CP850, T9)
- Encryption (encipher.it AES, RAR/ZIP with corrupted headers)
- External research (Google Street View, YouTube, Facebook, Wikipedia)
- Slovak language puzzles (anagrams, Latin names, translations)
