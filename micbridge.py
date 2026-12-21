"""MicBridge — Lightweight app that routes your speaker/headphone audio to a virtual mic cable."""
import threading
import tkinter as tk
from tkinter import ttk
import soundcard as sc

RATE, BLOCK = 48000, 1024
running = threading.Event()


def worker(src_name, dst_name, set_status, on_stop):
    try:
        src = sc.get_microphone(src_name, include_loopback=True)  # Loopback from speakers/headphones
        dst = sc.get_speaker(dst_name)                            # Virtual audio cable input
        with src.recorder(samplerate=RATE, blocksize=BLOCK) as r, \
             dst.player(samplerate=RATE, blocksize=BLOCK) as p:
            set_status("Running")
            while running.is_set():
                p.play(r.record(numframes=BLOCK))
    except Exception as e:
        set_status(f"Error: {e}")
    finally:
        running.clear()
        on_stop()


def main():
    root = tk.Tk()
    root.title("MicBridge")
    root.geometry("360x195")
    root.resizable(False, False)

    names = [s.name for s in sc.all_speakers()]
    src, dst = tk.StringVar(), tk.StringVar()
    status = tk.StringVar(value="Stopped")

    cable = next((n for n in names if "cable" in n.lower() or "virtual" in n.lower()), "")
    try:
        default = sc.default_speaker().name
    except Exception:
        default = names[0] if names else ""
    src.set(default)
    dst.set(cable)

    for text, var in (
        ("Audio Source (Headphones / Speakers)", src),
        ("Virtual Mic (Cable Input)", dst),
    ):
        ttk.Label(root, text=text).pack(anchor="w", padx=12, pady=(10, 0))
        ttk.Combobox(root, textvariable=var, values=names, state="readonly", width=48).pack(padx=12)

    btn = ttk.Button(root, text="Start")

    def set_status(msg):
        root.after(0, status.set, msg)

    def on_stop():
        def _reset():
            btn.config(text="Start")
            if status.get() == "Running":
                status.set("Stopped")
        root.after(0, _reset)

    def toggle():
        if running.is_set():
            running.clear()
            btn.config(text="Start")
            status.set("Stopped")
        elif src.get() and dst.get() and src.get() != dst.get():
            running.set()
            btn.config(text="Stop")
            status.set("Starting...")
            threading.Thread(
                target=worker,
                args=(src.get(), dst.get(), set_status, on_stop),
                daemon=True,
            ).start()
        else:
            status.set("Please select two different devices")

    btn.config(command=toggle)
    btn.pack(pady=12)
    ttk.Label(root, textvariable=status).pack()

    root.mainloop()
    running.clear()


if __name__ == "__main__":
    main()

