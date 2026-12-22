"""One line, at most 200 characters, for the reply that never sent.

The drafts compete on a simple rule: the excuse must confess the
real crime. Nobody forgets a text; they finish the conversation
privately and forget the audience was never invited.
"""
from pathlib import Path
from os import environ

EXCUSES = (
    ("handled",
     "Sorry - I read it, drafted three replies, picked the funny "
     "one, laughed at it myself, and my brain filed the whole "
     "exchange under 'handled.'"),
    ("fridge",
     "Your message arrived while I was staring into the fridge "
     "for answers, and by the time I closed it, three days had "
     "also closed."),
    ("screenshot",
     "I screenshotted your text to reply properly later, which "
     "my phone counts as a reply and my conscience now does too."),
)

LIMIT = 200


def best_excuse():
    ranked = sorted(EXCUSES, key=lambda item: item[0] != "handled")
    line = ranked[0][1]
    if len(line) > LIMIT or "\n" in line:
        raise SystemExit(f"excuse breaks the gate at {len(line)}")
    return line


def write_entry(line):
    folder = Path(environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print("filed under handled, again:", len(line))


if __name__ == "__main__":
    write_entry(best_excuse())
