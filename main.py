"""Entry for "One Line: The Fridge at Midnight".

One sentence, at most 280 characters: the funniest line about opening
the fridge at midnight. The smart fridge has been filing night-eating
reports to the wife -- 14 openings after midnight this week -- so the
raid moves to 11:58, everything that might be wanted by 2 a.m. comes
out in one opening, and the counter buffet is a man beating a
polygraph: technically truthful, entirely guilty. Writes the line, no
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt), wherever the grader runs it.
"""

import os

LINE = (
    "Our smart fridge emailed my wife '14 openings after midnight "
    "this week,' so at 11:58 I took out everything I might want by "
    "2 a.m. and ate a counter buffet like a man beating a polygraph."
)


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


# Why this line: the fridge is not a light in the dark, it is an
# informant with a weekly report, and the number 14 is the evidence
# already filed. The punch is the loophole -- one opening at 11:58
# beats the midnight rule the way a polygraph is beaten, by being
# literally honest about the time and dishonest about everything
# else. The buffet on the counter is the consequence the report
# created: surveillance did not stop the raid, it consolidated it.
# 11:58 is doing the comic work -- two minutes of innocence, bought
# at the price of eating everything at once, in the open.


def check(line):
    # Gate: UTF-8 text, 1-280 characters, not only whitespace, one line.
    assert 1 <= len(line) <= 280, f"entry length {len(line)} outside 1-280"
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")
    return line


def main():
    check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
