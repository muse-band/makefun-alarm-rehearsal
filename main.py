"""One-sentence excuse, spoken by the alarm clock that refused to ring.

The clock is not tired and it is not broken: it is an accomplice. It heard
last night's bathroom-mirror rehearsal of the sick voice, so at 6:15 it
kept quiet and let the performance happen. Two clock times, one physical
ritual, confession in the final clause.
"""

import os

SENTENCE = (
    "I kept quiet at 6:15 because at 11:47 last night you stood in the "
    "bathroom mirror rehearsing your sick voice, and I was not about to "
    "ruin a performance that polished."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
