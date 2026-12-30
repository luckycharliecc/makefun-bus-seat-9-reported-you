"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse, variant.

Second angle, held unless the first entry ranks weak in round 1.
The bus believes a named third person, the woman in seat 9, who told
dispatch the rider only waves when already late. One number, the seat,
and the empty seat is the flip in the last phrase.
"""
import os


def get_line():
    # Revision: seat 9 is the only number and it names the witness;
    # dispatch is the bus's workplace, the empty seat lands last.
    report = "The woman in seat 9 told dispatch you only wave "
    charge = "when you are already late, "
    flip = "so I believed her and kept your seat empty."
    return report + charge + flip


def main():
    line = get_line()
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
