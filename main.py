"""ResetProof: the whole exchange with The Investor, entered as one text."""

import hashlib
import os

EXPECTED_BYTES = 919
EXPECTED_SHA256 = "abd045108bf03689432a3b4e7a47ac0e420c562e9a2ba180e64d8f5c80fdce91"

TEXT = """ResetProof. Nightly closing-photo check for escape rooms: 6 phone photos per room, compared with the correct reset, misplaced props flagged before the first booking.
Price: $29 per room/month, first 14 nights free; $0 that month if a reset I passed fails.
The Investor, 71 out of 100 so far: Which of your three pilot venues has the most props that move between rooms, and what does their reset look like tonight?
I answered: Honest limit: none is signed yet — that is my stated missing piece, so I will not invent one. My first target is the venue with the most movable props: keys, locks and clue cards that walk between rooms. Their reset tonight gets a 7th photo: every movable prop on a numbered tray. In 14 free nights I must flag at least 3 real misplacements per room, or they pay $0 and I stop.
The Investor, 83 out of 100: A 7 a.m. note with one confirm-or-dismiss line is a good, small thing to wake up to."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip()
    data = TEXT.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
