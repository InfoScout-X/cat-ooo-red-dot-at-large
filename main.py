"""Cat's Out-of-Office

Gate: /output/entry.txt, UTF-8, 1-200 characters.
Revised: tighter clauses, and the food situation sets the return date.
"""

import os

ENTRY = "Out of office: my human is on vacation, so meetings are cancelled, the red dot is still at large, and I'll be asleep on this keyboard until the food situation improves."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the cat's out-of-office auto-reply.
# The voice has to be unmistakably a cat, not an office worker
# with whiskers glued on, so every clause is a feline priority:
# meetings exist only to be cancelled, the red dot is an open
# criminal case, and the keyboard is furniture for sleeping on.
# The owner's vacation is the trigger, but the cat treats it as
# a promotion — with the human gone, the cat is management now.
# Deadpan delivery matters: no exclamation marks, no "meow"
# sound effects, just bureaucratic calm applied to nonsense.
# The red dot "at large" gives the line its freshest image,
# because it turns a laser pointer into a fugitive the whole
# office should be worried about. Ending on the keyboard keeps
# the auto-reply frame: this message was typed by a sleeping
# animal, and any reply will be sat on.
