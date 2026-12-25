#!/usr/bin/env python3
"""Setting on Nine -- a toaster excuse built around inherited blame.

Craft notes for this particular line, kept with the code on purpose:

1. The dial is the evidence. A toaster cannot choose its own browning
   number, so pointing at the setting is the most honest defence it
   has, and also the pettiest, which is exactly the register wanted.
2. Nine is not a gentle number. It reads as near-maximum, the setting
   of someone who liked their toast basically cremated, so a single
   digit quietly tells the reader how black this breakfast became.
3. Giving that nine an owner -- the ex -- turns a kitchen accident
   into relationship archaeology. The appliance becomes the one
   witness who stayed in the flat after the breakup and kept the
   habits of the person who left, preserved in a plastic knob.
4. That is the first turn: the toaster is not confessing, it is
   testifying about somebody who is not even in the room anymore.
5. The second turn lands on the present owner, who never checked.
   Two words of negligence shift the guilt again, from the absent
   ex to the person now standing in the smoke holding a plate.
6. Between them, the toaster has done nothing but obey. It heated
   for exactly as long as it was told to heat, which makes its
   indignation feel earned rather than merely cute or random.
7. The voice therefore stays first-person and put-upon throughout:
   I am the one being judged, I am the one with the problem, while
   the humans rotate through my kitchen leaving settings behind.
8. The back half needs the punchline, so the line pivots from the
   factual chain of blame into therapy language. Trust issues is
   a phrase people aim at exes, so hearing an appliance claim it
   reframes the whole breakup joke from the appliance's side.
9. Then the final image brings it back to the body of the machine:
   a smoking slot. Abstract grievance becomes visible evidence,
   and the reader can picture the thin curl of smoke rising while
   the toaster delivers its little speech about its feelings.
10. Slot is deliberately the last noun. It is unmistakably toaster
    anatomy, it rhymes conceptually with the burnt toast itself,
    and ending there leaves smoke, not explanation, in the air.
11. The rhythm is three beats: your ex did this, you allowed this,
    and somehow I am the damaged one. Each clause is shorter on
    patience than the one before it, which sells the deadpan.
12. Somehow does a lot of quiet work. It is the word of someone who
    has rehearsed this argument in the dark between breakfasts and
    still cannot believe the verdict the household reached.
13. Nothing in the line says accident, sorry, or oops, because a
    guilty-but-defiant toaster would never waste its one line on
    an apology when it could file a complaint instead.
14. Length is kept tight so every phrase earns its place: ex,
    setting, nine, unchecked, trust issues, smoking slot. Six
    concrete hooks in one breath, no filler between them.
15. The humour is that the excuse is actually airtight. Strip the
    jokes away and the toaster is simply correct, which makes the
    owner's outrage look like the real malfunction in the kitchen.
"""

import os

# Revision after the local run: "left the setting on 9" names the dial
# explicitly instead of the vaguer "left me on 9", "you never checked"
# is sharper negligence than "never looked", and "somehow" replaces
# "now ... apparently" so the grievance lands drier and faster.
ENTRY_TEXT = (
    "Your ex left the setting on 9, you never checked, and somehow "
    "I'm the one with trust issues and a smoking slot."
)


def main() -> None:
    """Write the single excuse line to the grader's output folder."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
