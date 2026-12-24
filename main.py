"""Empty Mug, 3 PM: The Refill Text."""

import os

TEXT = "3 PM. Still empty. I've seen your calendar, and somehow I'm the only thing on it you keep ignoring. Refill me. Please."


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
