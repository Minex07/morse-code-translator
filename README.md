# Morse Code Translator

A desktop app that translates **text to Morse code and Morse code to text** in real time. It is written in Python with PySide6 (Qt) and has a purple, rounded interface.

## Features

- Two-way translation that updates as you type, with a button to switch the direction
- Reference window with the whole Morse alphabet (the **ABC** button)
- On-screen virtual keyboard
- Audio playback of the Morse code (**Play Audio**)
- Morse input with the space bar: a short press is a dot, a long press is a dash

Supported characters: letters `A-Z`, digits `0-9` and spaces. In Morse code a space between words is written as `/`. Punctuation and non-ASCII letters (for example Romanian diacritics) are skipped.

## Run it

You need Python 3.9 or newer.

```bash
pip install PySide6
python Main.py
```

## How to use it

- **Text → Morse:** type text in the field and the Morse code appears below.
- **Morse → Text:** press the mode button, then type dots, dashes and spaces (use `/` between words).
- **Space bar input:** tick *Enable Morse Input*. Short press = dot, long press = dash, `Enter` completes the character, `Esc` clears it, and a character is also completed after 2 seconds without input. The window itself has to be focused, so do not click inside the text field while you tap.
- **Audio:** works out of the box on Windows (`winsound`). On other systems install `pygame` and `numpy` (`pip install pygame numpy`).

## Files

| File | What it does |
|---|---|
| `Main.py` | starts the app and applies the style sheet |
| `Window_design.py` | main window, the alphabet dialog and the virtual keyboard |
| `Window_logic.py` | space bar input handler and audio player |
| `translator.py` | the Morse dictionary and the translation functions |

## Known limitations

- Space bar input works in Text → Morse mode only. It cannot produce a space between words.
- In Morse → Text mode, typing a character that is not a dot, a dash, a space or `/` shows a warning pop-up.
- Audio playback blocks the window while it plays.
- On start the console prints Qt warnings about the unsupported `transform` style property; they are harmless.
