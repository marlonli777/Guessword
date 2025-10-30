# guessword 

An advanced, zero-dependency **word-guessing game** (Hangman-style) written in pure Python.
It supports difficulty levels, a **Daily Challenge** (same word for the day), **Hard Mode** (no repeated letters), a one-time **Hint** (costs 1 life), a progressive **ASCII figure**, and **JSON stats** (win rate, streaks, fastest win time, accuracy).
Perfect for a 3-minute in-class demo; use the CLI or the optional GUI for a nice Padlet screenshot.

---

## Quick Start

**Requirements:** Python 3.8+ (no `pip install` needed).
**Optional (GUI):** Tkinter (bundled on Windows/macOS; on Linux: `sudo apt-get install python3-tk`).

```bash
# From the project root (the folder that contains these .py files):
python main.py        # Run the command-line version (recommended)
# Optional GUI:
python ui_tk.py
```

---

## Project Structure

```
guessword/
├─ config.py       # Constants: difficulties, ASCII stages, file names, fallback words
├─ wordbank.py     # Loads word list (with fallback), filters for Hard Mode
├─ stats.py        # JSON persistence: win rate, streaks, fastest win, accuracy
├─ models.py       # Player / Round data models (round logic, timing)
├─ game.py         # CLI: menus, Daily/Hard, round loop, rendering, input handling
├─ main.py         # CLI entry point: python main.py
├─ ui_tk.py        # Optional Tk GUI: python ui_tk.py
└─ words.txt       # Optional: one word per line (letters only, length ≥ 3)
```

---

## How to Play

- **Choose a difficulty** (controls lives and word length range).
- **Choose a mode:**
  - **Normal**: standard random word.
  - **Daily**: deterministic word for the current date (seeded by date + difficulty + Hard).
  - **Hard Mode**: words contain **no repeated letters**.
- **Inputs:**
  - Type a **single letter** (case-insensitive). Correct guesses reveal letters; wrong guesses cost 1 life.
  - `!hint`: one-time hint reveals a random hidden letter (costs 1 life; unavailable if already used/no lives/no letters left).
  - `!quit`: exit the game.
- **Win/Lose:** Reveal all letters to win; hit 0 lives to lose.
- **Friendly start:** If the secret contains `e/a/o`, one of them is revealed at the beginning.
- **ASCII figure:** Starts with an empty gallows and grows step-by-step as mistakes (or hint) occur.

---

## Data Files

### `words.txt` (optional)
- Place it in the project root; **one word per line**, letters only (`a–z`), length ≥ 3.
- If missing/empty/invalid, the program **falls back** to a built-in word list (and prints a notice).
- Example:
  ```
  python
  university
  algorithm
  container
  ```

### `stats.json` (auto-generated)
- Fields: `games, wins, current_streak, best_streak, best_time, guesses, hits`
- **Accuracy** = `hits / guesses * 100%` (only **new & valid** letter guesses count; repeated/non-alphabetic inputs are ignored).
- **Fastest** = shortest time among **winning** rounds (seconds, two decimals).
- If the file is corrupted, it is **reset to defaults** automatically.

---

## Features

- ✅ Pure standard library, zero external dependencies
- ✅ Multiple difficulties + progressive **ASCII** stages
- ✅ **Daily** deterministic word
- ✅ **Hard** mode (no repeated letters)
- ✅ One-time **Hint** (costs 1 life)
- ✅ **JSON stats**: win rate, streaks, fastest time, accuracy
- ✅ Robust I/O: graceful fallback for missing/invalid `words.txt` and corrupted `stats.json`
- ✅ Input validation: case-insensitive; repeated/non-alphabetic inputs don’t consume lives or affect accuracy

---

## Design & Advanced Concepts (for rubric alignment)

- **OOP design:** `Game / WordBank / Stats / Player / Round`
- **File I/O + JSON persistence** (with **graceful recovery**)
- **Timing & deterministic randomness** (Daily uses a reproducible seed)
- **Type hints & `dataclass`** for maintainability

> Meets the “Advanced Concepts (≥2)” requirement; modular structure + documentation support “Structure & Documentation”.

---

## Edge Cases & Assumptions

- **Inputs:** case-insensitive; non-alphabetic or repeated letters → ignored (no life loss, not counted in accuracy).
- **Word list:** each line must be letters only; invalid lines are skipped. Missing/empty file → fallback to built-in words.
- **Stats:** corrupted `stats.json` → automatically reset to defaults.
- **Fastest win:** updated only after winning rounds (two decimal places).

---

## Troubleshooting

- **Module not found / ImportError:** run from the **project root**: `python main.py`.
- **GUI can’t start (Tk not found):** on Linux install Tk: `sudo apt-get install python3-tk`, or use the CLI.
- **`words.txt` ignored:** ensure UTF-8 text, one word per line, letters only, length ≥ 3.
- **`stats.json` error:** delete the file; the program will recreate it.

---

## Padlet Submission Snippet

**Title:** *guessword — Daily & Hard Mode*
**~100-word Description:**
*A modular, command-line word-guessing game with difficulty levels, a one-time hint, and a progressive ASCII figure. It adds a Daily Challenge (deterministic word per day) and a Hard Mode that selects words with no repeated letters. The game stores persistent stats (games, wins, streaks, fastest win time, accuracy) in JSON and gracefully handles missing/corrupt files. Inputs are validated (case-insensitive; repeated/non-alphabetic guesses are ignored). Built only with Python’s standard library using an OOP design (Game, WordBank, Stats, Player, Round). No external dependencies; run with `python main.py`. An optional Tkinter UI is included for a clean demo screenshot.*

**Screenshot tips:**
- CLI: show 2–3 ASCII stages + a `!hint` moment.
- GUI: show word mask, hearts for lives, ASCII area, and “Used” letters.

---

## License / Author

Coursework for learning and demonstration.
Author: *<Rongxing Li / 550415662 / Tutorial 5>*

