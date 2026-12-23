"""Elevator excuse one-liner entry for make.fun.

One English line, at most 160 characters, in the elevator's own
first-person voice: its excuse for stopping between floors. The
frozen winning line is petty revenge with a meter running -- a
tenant kicked the elevator's door every morning for a year, so on
moving day, while his movers charge $90 an hour, the elevator stops
between floors 3 and 4 to enjoy the arithmetic. The wording is final.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. The year of daily
kicks is the grudge that makes the stop deliberate rather than a
breakdown; moving day is the one day the tenant cannot shrug off a
delay, because the movers bill by the hour whether they are moving
furniture or standing in a stalled car; the $90 rate is the meter
the elevator is watching; and "enjoy the arithmetic" is the machine
voice landing in the back half -- it does not rage, it calculates,
and every minute between floors 3 and 4 is a line item on the
tenant's bill. Remove the hourly rate and the revenge costs
nothing; remove the year of kicks and the stop is mere spite
without a ledger behind it. The tenant bears the money stake, the
elevator keeps the grudge, and the scene retells itself in one read.

The timing is the audit trail: a year of small insults, repaid in
one stalled ride on the single day delay is priced by the hour.
The elevator never has to say it is angry; the invoice says it.

That hourly rate is the revenge meter precisely because it runs
without the elevator doing anything further: the longer the car
sits, the larger the tenant's bill grows, so inaction itself
becomes the punishment and the elevator only has to watch the
total climb.
"""

import hashlib
import os

ENTRY = (
    "A tenant kicked my door every morning for a year, so today, "
    "while his movers charge $90 an hour, I stopped between 3 and 4 "
    "to enjoy the arithmetic."
)
MAX_ENTRY_CHARS = 160  # bounty gate: one line, 1-160 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "abf5d8bc5582f4cdf5ca488b771d4f4ded1813a97f07e5c5e462fab7dd9ffc41"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, and the SHA-256 pin are all checked
    here so any drift from the judged wording stops the run before
    entry.txt is written, rather than silently shipping a variant.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    an unset or empty value falls back to /output so a plain
    ``python3 main.py`` still lands entry.txt where the bounty
    gate reads it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness.

    Validation runs before any file is touched, so a broken edit
    to ENTRY fails without leaving a stale entry.txt behind for
    the harness to grade by mistake.
    """
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
