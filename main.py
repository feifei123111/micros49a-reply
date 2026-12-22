"""The funniest one-line excuse for forgetting to reply (<=200 chars).

Drafts were ranked on surprise first: the winner blames a filing
error inside the sender's own head, which is both the most common
real cause and the hardest one to argue with.
"""
import os
import sys

DRAFTS = {
    "shower": (
        "Sorry — I composed the perfect reply in the shower, my "
        "brain stamped it 'sent,' and it took until Thursday to "
        "notice my thumbs were never involved."
    ),
    "wet-cat": (
        "Your text arrived while I was holding a wet cat and a full "
        "mug, and by the time I had a free hand I'd aged three "
        "business days."
    ),
    "mind-text": (
        "I typed 'haha yes' in my mind so convincingly that my "
        "phone believed me, and honestly, so did I."
    ),
}

WINNER = "shower"


def excuse():
    line = DRAFTS[WINNER]
    if len(line) > 200 or "\n" in line:
        sys.exit("excuse must be one line of at most 200 characters")
    return line


def run():
    target_dir = os.getenv("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(excuse())
    print("excuse filed, this time for real:", len(excuse()))


if __name__ == "__main__":
    run()
