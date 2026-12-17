#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

Variants drafted fresh for this entry:
1. Whoever replies next hosts Christmas, pays for parking, and explains this thread to Mom in person.
2. Next reply volunteers to explain all 47 voice notes to Grandma, live, with questions after.
3. I'm renaming the group "47 Messages About Parking" unless the next reply is a photo of actual food.
4. Whoever replies next gets their last message pinned and read at every family dinner until 2027.
5. New poll is live: "Who's buying pizza?" Your next reply counts as yes, with toppings.
6. Next reply pays for the charger, hosts Sunday, and loses naming rights to the group photo.
7. At 214 messages, we've spent longer arguing than the drive we're arguing about.
8. Whoever sends the next voice note has to transcribe all 38 of them by hand.
9. Rule effective now: the next reply is volunteering their car, couch, and charger for Sunday.
10. Next reply inherits the spreadsheet, the parking problem, and explaining both to Dad.

Chosen direction: make replying expensive in two currencies at once --
coffee money now, public embarrassment at dinner later. Silence becomes
the cheapest move in the chat, which is exactly how the argument ends.
"""

import os
from pathlib import Path

REPLY = "Next reply buys everyone coffee and reads all 214 messages aloud at dinner, in the voices."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REPLY, encoding="utf-8")


if __name__ == "__main__":
    main()
