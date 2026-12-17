"""Emit a feline resignation note for the make.fun bounty."""

import os

ENTRY = (
    "Dear Management, I resign effective immediately: you mistook my "
    "slow blink for consent to belly rubs, creating a hostile work "
    "environment."
)


def main() -> None:
    # Paw-print check: this whiskered notice must stay one tidy line,
    # brief enough for the gate and formal enough for the litter-box HR file.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
