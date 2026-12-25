"""One-line excuse for being late to work (1-140 chars, entry.txt)."""

import os

TEXT = (
    "Sorry\u2014at 8:47 I was rehearsing this excuse in the lobby mirror; "
    "Priya, my boss, watched all 14 takes, then asked for take 15 live."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
