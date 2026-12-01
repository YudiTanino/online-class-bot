# Google Meet Auto-Join Bot

Python bot for Windows that joins scheduled Google Meet classes automatically, by controlling
the mouse and keyboard.

I built this during remote classes, when my schedule had many classes back to back with only
about 10 minutes between them. The goal was to use those breaks freely, without keeping track
of which class came next or stopping to join it. It was also a programming challenge I set
for myself.

This is the first version, based on screen coordinates. A later version using Selenium was lost.

## How it works

1. Reads the day's classes from `classes.xlsx` (name, link, start and end time).
2. Waits until a few minutes after the class starts and opens Chrome. Joining a bit late is
   intentional: if I was away from the computer when the call opened, I would not end up alone
   with the teacher in an empty call, unable to answer.
3. Pastes the class link into the address bar, turns off the microphone and the camera,
   and clicks the join button.
4. Closes Chrome shortly before the scheduled end, for the same reason: classes often ended
   early, and the bot should not stay in an empty call.
5. Moves on to the next class.

If the bot starts late (for example, the computer was turned on after a class began), it still
joins, unless most of the class has already passed. Joining near the end would not be polite.

While it runs, the bot disables the screen saver and restores the original setting at the end.

## Setup

Requires Windows and Python 3.

```bash
pip install -r requirements.txt
python setup.py
```

`setup.py` creates `config.json` with default values. Adjust them to your screen:

| Key | Meaning |
|---|---|
| `PROFILE_SELECTOR` | `true` if Chrome asks which profile to open |
| `PROFILE` | screen position of the profile to click |
| `LINK_FIELD` | screen position of the address bar |
| `MICRO`, `CAMERA`, `JOIN` | screen positions of the microphone, camera and join buttons |
| `JOINING_DELAY` | how long after the start time to join, in seconds |
| `EARLY_QUIT` | how long before the end time to leave, in seconds |
| `TOLERANCE` | when starting late, the fraction of the class after which the bot no longer joins (e.g. `0.6`) |

To find a screen position, uncomment the line `print(win32api.GetCursorPos())` in `bot.py`,
run it with the mouse over the target and stop it with `Ctrl + C`.

Then fill in `classes.xlsx`, one class per row, in chronological order:

| link | hour_start | min_start | hour_end | min_end | class |
|---|---|---|---|---|---|
| https://meet.google.com/... | 8 | 0 | 9 | 40 | Example class |

## Usage

```bash
python bot.py
```

Or run the `.bat` file. To start the bot together with Windows, place a shortcut to the
`.bat` file in the startup folder (`Win + R`, then `shell:startup`).

## Limitations

- Windows only.
- The click positions depend on the screen resolution and window layout.
- The Chrome path is fixed to `C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`.
- When a class ends, the bot closes **all** Chrome windows.
- The bot works by moving the mouse and pressing keys, so using the computer while it joins
  a class can make it click in the wrong place. Joining is also slow, since the bot waits
  fixed times between steps.
