#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI, funny and honest at once.
"""

import os

LINE = "I say 'as an AI' the way you say 'no offense' right before saying something offensive."


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear stale files inside /output, never the folder itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
