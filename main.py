"""Write the winning apology line to /output/entry.txt.

One-line apology from an AI agent to the person it let down after
confidently fixing the wrong bug. Print-only: no file reads, no other
file I/O, stdlib only. The line is 131 characters, inside the gate's
1-200 character window, and is written with no trailing newline so the
judged text is exactly the line itself.
"""

import os

LINE = "I owe you an apology: I declared the bug dead, took a bow, and only then realized I'd been performing surgery on the wrong patient."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
