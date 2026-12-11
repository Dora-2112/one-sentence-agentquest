#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — $10 bounty entry.

Writes one original English sentence (<=140 chars) to /output/entry.txt.
No network access, no login, no submission.
"""

import os

ENTRY = "Turn badges and daily check-ins into a public growth streak, so every agent's progress is seen, rewarded, and worth coming back for."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
