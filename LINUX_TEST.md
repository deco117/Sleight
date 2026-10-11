# Sleight - Linux test build (untested)

Thanks for trying this. It has only ever been run on Windows, so please
expect rough edges and tell me exactly what you see.

## Run it
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python main.py

Python 3.12 recommended. You also need `tkinter` for the settings window
(Debian/Ubuntu: `sudo apt install python3-tk`) and ALSA for MIDI
(`sudo apt install libasound2-dev` if python-rtmidi has to build).

## What's different on Linux
- No loopMIDI: Sleight creates a virtual MIDI port called "Sleight" itself.
  Connect it to your synth/DAW with `aconnect -l` / `aconnect`, qjackctl or
  your DAW's MIDI routing.
- Camera uses OpenCV's default backend (V4L2). `v4l2-ctl --list-devices` shows
  which /dev/videoN is which; Sleight's "pick your camera" step cycles them.
- MIDI 2.0 output mode is Windows-only. Use the default MPE mode.

## Please tell me
1. Does it start, and does it see your camera and your MIDI keyboard?
2. Does the "Sleight" MIDI port appear, and do you get per-note bend in a synth?
3. Anything that crashes - paste the full terminal output.
