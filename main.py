"""The Pettiest Line a Program Ever Delivered - make.fun entry.

Writes one line (140 characters at most) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = "The app asked me to rate it one second after crashing, then crashed again when I tapped one star."


def main():
    # Gate the bounty enforces: UTF-8 text of 1 to 140 characters, not
    # only white space. Refuse to write anything that would fail it.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the 1-140 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
