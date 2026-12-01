"""Standup Alibi Sprint.

One sentence, the funniest excuse for missing the morning standup:
the engineer posts "no blockers" in the async thread at 9:28, then the
laptop starts a 47-minute update, so the written update technically
shows up to standup while the engineer does not. The joke grows out of
the real standup ritual — the async thread, the three-word update, the
morning machine update — and the punch lands in the final clause. The
excuse is honest in its own absurd way: attendance was outsourced to a
sentence, and the sentence did the job.
"""

import os

ENTRY = (
    "I wrote \"no blockers\" in the thread at 9:28, then my laptop "
    "updated for 47 minutes, so technically my update attended and "
    "I didn't."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
