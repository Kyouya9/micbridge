# MicBridge

A tiny, lightweight desktop app that captures your speaker/headphone audio and routes it to a virtual microphone cable.

## Quick Start (Windows)
1. Install [VB-Cable](https://vb-audio.com/Cable/) (restart if prompted).
2. Download `MicBridge.exe` from the [Releases](https://github.com/Kyouya9/micbridge/releases) page.
3. Open **MicBridge**, select your headphones/speakers as **Audio Source** and **CABLE Input** as **Virtual Mic**, then click **Start**.
4. In Discord or your game, select **CABLE Output** as your microphone.

## Run from Source (Windows / Linux)
```bash
pip install soundcard numpy
python micbridge.py
```

On Linux, create a virtual sink first:
```bash
pactl load-module module-null-sink sink_name=micbridge
```
Then pick `Monitor of micbridge` as your microphone in Discord or your game.

## Build Windows Executable
```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name MicBridge micbridge.py
```

