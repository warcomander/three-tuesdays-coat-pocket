#!/usr/bin/env python3
"""Three Tuesdays in Your Coat Pocket.

The keys keep the receipts: three Tuesdays spent forgotten in a coat
pocket next to the cough drops. So tonight the lock-in is deliberate,
and the spare key gets framed for it. The grievance is measured in
weekdays, the evidence is pocket lint and lozenges, and the blame
reversal lands on the very last words.

Writes exactly one sentence (no title, no surrounding quotes, no
trailing newline) to entry.txt in OUTPUT_DIR when set, else /output.
Gate: UTF-8, 1-200 characters, not whitespace only.
"""

import os
from pathlib import Path

ENTRY = (
    "Three Tuesdays in your coat pocket with the cough drops, "
    "so we locked ourselves in and let the spare take the blame."
)
EXPECTED_LENGTH = 116


def validate(entry: str) -> str:
    """Fail closed on anything the sealed gate or judge would reject."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry length {len(entry)} outside 1-200 gate")
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError("entry length changed from the chosen sentence")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing padding")
    if any(ch in entry for ch in "\r\n\t"):
        raise ValueError("entry must be a single clean line")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII English")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip as UTF-8")
    # Exactly one sentence: a single terminal full stop, no spill
    # into a second sentence the judge would count as a fault.
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # The measured neglect must stay concrete: a counted number of
    # Tuesdays, the coat pocket they were abandoned in, and the
    # cough drops they kept company with.
    for detail in ("Three Tuesdays", "coat pocket", "cough drops"):
        if detail not in entry:
            raise ValueError(f"entry lost its concrete detail: {detail}")
    # The excuse itself must stay explicit and in the keys' own
    # first-person-plural voice: they locked themselves in, on
    # purpose, and the spare takes the blame for it.
    if "we locked ourselves in" not in entry:
        raise ValueError("entry lost the keys locking themselves in")
    if not entry.endswith("let the spare take the blame."):
        raise ValueError("entry lost its final blame reversal")
    # Order is the joke: counted neglect first, the deliberate
    # lock-in second, the framed spare only at the very end.
    beats = ("Three Tuesdays", "cough drops",
             "we locked ourselves in", "let the spare take the blame.")
    positions = [entry.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("entry beats are out of order")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != entry or len(written) != EXPECTED_LENGTH:
        raise RuntimeError("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
