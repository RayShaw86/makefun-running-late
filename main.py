"""One-line excuse for running late today (make.fun round11)."""

import os

LINE = "My GPS kept recalculating my route to work and eventually just whispered, 'You know what, turn back to bed — even traffic agrees you deserve a nap.'"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
