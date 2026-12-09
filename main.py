"""Best Excuse Wins entry.

Writes one excuse for missing a deadline to /output/entry.txt.
The line's engine is a small, sayable humiliation: the work was
finished on time, then three days vanished in the Drafts folder
over whether one polite sign-off sounded angry. It is specific
rather than stock, the turn lands on the last word, and anyone
who has ever re-read a sent-folder email at 2 a.m. can hear it
in their own voice.
"""

import os

ENTRY = (
    "I finished on time, then spent three days in Drafts "
    "deciding whether 'Regards' sounded angry."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written.

    The gate accepts UTF-8 text of 1 to 140 characters, not only
    white space. The brief also asks for a single sentence, so
    reject newlines and any sentence terminator before the final
    full stop; an excuse that fails here must never reach the
    judge.
    """
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = entry[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError("entry must be a single sentence")
    # Round-trip through UTF-8 so an unencodable character fails
    # here, on our machine, instead of in the grader's sandbox.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(ENTRY)


if __name__ == "__main__":
    main()
