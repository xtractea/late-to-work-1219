import os
from pathlib import Path

# Escalation ladder: choose the rung that is ridiculous yet sayable.
LADDER = [
    "Traffic was awful.",
    "My elevator stopped at every floor to gossip.",
    "My neighbour's parrot learned my alarm and now performs it at random — today's encore was 9:40, after the real one."
]

def choose(ladder, boldness=2):
    # Boldest rung by default; clamp so a stray index cannot overrun.
    return ladder[max(0, min(boldness, len(ladder) - 1))]

if __name__ == "__main__":
    line = "Sorry I'm late: " + choose(LADDER)
    assert "\n" not in line
    out = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(line)
