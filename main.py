"""Writes a short letter to a friend after a first crypto mistake."""

import os
from pathlib import Path

LETTER = (
    "Hey — breathe first. I know that hot, hollow feeling when you realize "
    "what you just clicked, and it does not make you foolish; it makes you "
    "new, which is a different thing entirely. I have stood exactly there, "
    "refreshing a screen as if staring could undo it.\n\n"
    "Here is the one lesson I kept: never move money while your heart is "
    "racing. Excitement and panic both lie about urgency. Walk away, make "
    "tea, reread the address slowly tomorrow — the good chances survive a "
    "night's sleep, and the bad ones usually don't.\n\n"
    "You paid tuition for that lesson, same as most of us. Keep the receipt, "
    "keep your curiosity, and start smaller next time. I'm proud you tried, "
    "and I'm not going anywhere."
)


# One lesson only, so it stays with the reader.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
