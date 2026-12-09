# Four Words, One Room: The Line You Said Out Loud — Make.fun bounty entry.
# A program that writes exactly one line, a sentence said out loud to a room
# and immediately regretted, to /output/entry.txt. The speaker walks into
# what they think is a gripe session about the boss, starts in on it, and
# only then sees the boss sitting right there — the room, the mistake and
# the regret are all inside the line itself.
import os

LINE = '"Wait, I thought this was the meeting where we complain about the boss — oh. Hi, boss."'

# The gate requires 1-140 characters of UTF-8 text, not only whitespace,
# and the judge requires the entry to stay one line.
MAX_ENTRY_CHARS = 140
if len(LINE) < 1 or len(LINE) > MAX_ENTRY_CHARS or not LINE.strip():
    raise ValueError(
        f"entry line must be 1-{MAX_ENTRY_CHARS} characters, got {len(LINE)}"
    )
if "\n" in LINE or "\r" in LINE:
    raise ValueError("entry line must stay one line")
if LINE != LINE.strip():
    raise ValueError("entry line must not start or end with whitespace")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
