#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, with stretches, eye rest, posture work and a breathing
reset every day. Only the Python standard library is used.
"""

import os

PLAN = (
    "7-DAY DESK-BREAK PLAN: 5 min/day, no equipment. Daily: stretches, "
    "eye rest, posture, breathing (in 4, out 6, x4). Move gently, stop "
    "if it hurts.\n"
    "MON 10:00 Neck: chin tucks 5s x5; neck stretch, ear to shoulder, "
    "15s each; shoulder rolls x10; gaze 20 ft, 20s; breathe x4.\n"
    "TUE 11:00 Shoulders: arms overhead 15s; cross-body stretch 15s "
    "each; blade squeeze 5s x5; blinks x10; breathe x4.\n"
    "WED 14:00 Eyes/posture: 20-20-20, every 20 min gaze 20 ft, 20s; "
    "sit tall, feet flat, 30s; forearm stretch 15s each; breathe x4.\n"
    "THU 10:30 Spine: seated twist 15s each; chair cat-cow x5; side "
    "bends 10s each; gaze 20 ft, 20s; breathe x4.\n"
    "FRI 15:00 Hands: prayer stretch 15s; wrist stretch 15s each; "
    "finger spreads x10; shoulders back 30s; gaze 20s; breathe x4.\n"
    "SAT 09:00 Whole body: hamstring stretch 20s each; chest opener, "
    "shoulders back, 15s; calf raises x10; gaze 20 ft, 20s; breathe x4.\n"
    "SUN 18:00 Wind-down: seated fold 20s; neck stretch 15s each; "
    "shoulder rolls x10; eyes closed, blinks x10; breathe x6."
)


def main():
    text = PLAN
    if len(text) > 1000:  # safety net; verified <= 1000 at build time
        cut = text.rfind("\n", 0, 1000)
        text = text[: cut if cut > 0 else 1000]
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
