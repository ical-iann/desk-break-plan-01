"""Seven-Day Desk-Break Plan — writes the plan text to /output/entry.txt.

Deterministic, no network, no input. The plan is a fixed string: one
routine per day, five minutes or less, no equipment, at your desk.
"""

from pathlib import Path

PLAN = """SEVEN-DAY DESK-BREAK PLAN — 5 minutes a day, no equipment. Stop if anything hurts.
Day 1 — Neck & shoulders, 10:30: Turn head left, hold 10s, then right, hold 10s; repeat twice. Shrug up, hold 5s, release; repeat 5x.
Day 2 — Eyes, 11:00: Look 6 m away for 20s, blink slowly 10 times, trace a slow figure-8 with your eyes twice.
Day 3 — Posture, 14:00: Sit tall, feet flat. Squeeze shoulder blades, hold 5s; repeat 8x. Reach arms overhead, hold 10s.
Day 4 — Hands & wrists, 10:30: Spread fingers, hold 5s, make a fist, hold 5s; repeat 5x. Pull each hand gently back, hold 10s per side.
Day 5 — Back, 15:00: Seated twist left, hold 10s, then right, hold 10s; twice. Stand, hands on hips, lean back slightly, hold 5s; repeat 3x.
Day 6 — Legs, 11:00: March in place 30s, then 10 calf raises holding your desk. Seated, straighten each leg, hold 5s; repeat 5x per leg.
Day 7 — Breathing, 16:00: Breathe in 4 counts, out slowly 6; repeat 6x. Finish with a slow neck roll each way and a tall stretch, 10s."""


def main() -> None:
    text = PLAN.strip() + "\n"
    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
