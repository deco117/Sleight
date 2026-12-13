# Sleight beta: Mac, Linux and a Windows fix

> **This is a beta and it needs full testing.** It may have errors. The Mac and
> Linux versions have only been built and self-tested on automated build
> machines. **Nobody has yet run them with a real webcam and keyboard.**
> Please [report what you find](https://github.com/deco117/Sleight/issues/new),
> including when it works.

The normal Windows release is unchanged. Use that unless you want to test.

| Download | For |
|---|---|
| `Sleight-beta-macos-apple-silicon.tar.gz` | Macs with an M1 or newer chip, macOS 14 or later |
| `Sleight-beta-linux-x86_64.tar.gz` | 64-bit PCs, Ubuntu 22.04 or anything newer |
| `Sleight-beta-windows-x64.zip` | Windows 10/11, testing the fix below |

Intel Macs are not supported (the hand-tracking library has no Intel Mac
version). There is no iPhone or iPad version.

## What's new
- Fix to try for [issue #1](https://github.com/deco117/Sleight/issues/1),
  expression stopping after a while until the Sleight window is clicked:
  Sleight now asks Windows and macOS not to slow it down in the background.
  **Not yet confirmed**, because I could not reproduce it.
- The console line now shows the camera's frame rate as well.
- Sleight no longer picks its own port, or Linux's "Midi Through", as your keyboard.
- The Windows beta does not include MIDI 2.0 output. Use the normal release for that.

## Mac
No loopMIDI needed: Sleight creates a MIDI port called **Sleight** itself.
The app is not signed by Apple, so macOS blocks it until you clear the
download flag. In Terminal:

    cd ~/Downloads
    tar xzf Sleight-beta-macos-apple-silicon.tar.gz
    xattr -dr com.apple.quarantine Sleight
    ./Sleight/Sleight

macOS will ask to let Terminal use the camera. Allow it, then run the last line
again.

## Linux
No loopMIDI needed: Sleight creates the **Sleight** port itself (connect it in
your DAW, qjackctl or with `aconnect`).

    sudo apt install libasound2 libegl1 libgles2 libgl1
    tar xzf Sleight-beta-linux-x86_64.tar.gz
    ./Sleight/Sleight

MIDI 2.0 output is Windows-only; leave the output mode on MPE.

## Run from source instead
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt -c constraints-unix.txt
    python main.py

## What to put in a report
1. Your computer, operating system version, keyboard, webcam and DAW.
2. Did it start, see the camera and see the keyboard?
3. Did the **Sleight** port appear, and did you get per-note bend in a synth?
4. Play for a few minutes with your DAW in front. Does expression keep working?
5. The text from the console window, including the `perf:` lines.
