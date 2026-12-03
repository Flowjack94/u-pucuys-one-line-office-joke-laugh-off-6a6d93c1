#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single office joke (one line, at most 200 characters)
to /output/entry.txt.
"""
import os

ENTRY = "Dave hit reply-all to 412 people just to say 'thanks', so now 38 of them are replying-all to beg everyone to stop replying-all."
# The joke turns on a fresh office artefact: one polite reply-all (412 recipients)
# escalates into 38 more reply-alls begging everyone to stop replying-all.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
