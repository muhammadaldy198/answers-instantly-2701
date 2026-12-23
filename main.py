"""Emit the queue-instantly call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "91,579 Bitcoin payments wait in line; "
    "AI answers instantly."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Payments wait, answers instant.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
