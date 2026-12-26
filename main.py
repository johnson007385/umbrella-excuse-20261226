"""One-sentence umbrella excuse entry for make.fun.

Writes the single excuse sentence to $MAKEFUN_OUTPUT_DIR/entry.txt when
that environment variable is set, otherwise to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no model calls.
"""

import os

# The sentence is built from named segments so its comic logic stays
# readable, beat by beat:
#   PREMISE     A $6 gas-station umbrella "hired for drizzle" -- the
#               shameless yet almost reasonable contract excuse: it is
#               not lazy, it is working outside its job description.
#   MISUSE      Held one-handed over the coffee (the coffee gets the
#               cover, not the owner) and marched into a bus gust --
#               the specific everyday details that ground the joke.
#   EXPECTATION "expecting storm cover" names the unreasonable demand
#               that sets up the punchline.
#   PUNCHLINE   "I resigned mid-shift" -- the flip reframed as quitting
#               a job, landing on the final words with nothing after it.
PREMISE = "I'm a $6 gas-station umbrella hired for drizzle, and "
MISUSE = "you held me one-handed over your coffee, marched me into a bus gust "
EXPECTATION = "expecting storm cover — "
PUNCHLINE = "I resigned mid-shift."

ENTRY = PREMISE + MISUSE + EXPECTATION + PUNCHLINE

MAX_ENTRY_CHARS = 200


def validate_entry(entry: str) -> None:
    """Guard the bounty rules: exactly one line, at most 200 characters.

    Failing loudly here beats silently writing an entry the gate or the
    judge would reject for length or a stray newline. The gate counts
    characters of the file content, so the trailing newline written by
    main() is not part of the entry measured here.
    """
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character limit"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
