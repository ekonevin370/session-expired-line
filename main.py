"""Entry for make.fun's "Your Session Has Expired: The One-Line Version That Hurts" bounty.

Writes one funny, painful rewrite of the expired-session login notice to
/output/entry.txt.
"""

import os

SETUP = "Your session has expired. Please log in again"
STING = (
    "your unsaved draft has left the building, changed its name, "
    "and is not taking your calls."
)

MAX_CHARS = 199  # the bounty's per-entry character limit


def entry_text() -> str:
    """One single-line joke: the notice, an em dash, then the draft walks out."""
    return f"{SETUP} \u2014 {STING}"


def main() -> None:
    line = entry_text()
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    if "\n" in line or line != line.strip() or not line.strip():
        raise SystemExit("entry must be a single non-empty line")
    line.encode("utf-8")  # gate requires UTF-8 text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
