"""The Funniest Excuse for Missing a Meeting (make.fun entry).

Writes one excuse line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = (
    "Sorry I missed it—my calendar reminded me so aggressively I hid "
    "from my laptop until it gave up."
)


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
