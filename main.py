"""Vanilla-Coffee Praline Simmer Pot: a balanced room scent recipe."""
import os

ENTRY = (
    "Vanilla-Coffee Praline Simmer Pot (room scent only)\n"
    "Stage 1: in a 1.0L pan, 500.0ml water, 12.0g coarsely ground dark coffee, 5.0g crushed toasted hazelnuts, 2.0g cocoa, 1.0g cinnamon, 0.5g salt. Heat to 80.0C, never boil, barest simmer 10.0 minutes.\n"
    "Stage 2: stir in 14.0g vanilla sugar, 4.0g orange peel (no white pith), 0.3g cracked cardamom; hold 75.0C 10.0 minutes. Late vanilla keeps its perfume from cooking off. Attended, away from children/pets; never on skin; water only, no alcohol.\n"
    "Scent: vanilla custard first, dark roast underneath, warm praline centre, orange-cardamom lift; neither note wins.\n"
    "Refresh at 45.0 minutes: 100.0ml hot water, 2.0g coffee, 2.0g vanilla sugar; discard after 2.0 hours. Bitter: +2.0g vanilla sugar. Sweet: +2.0g coffee. Flat: +1.0g orange peel."
)
CAP = 800


def main():
    assert ENTRY.isascii(), "entry must be ASCII"
    assert 1 <= len(ENTRY) <= CAP, f"recipe is {len(ENTRY)} chars, cap is {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as handle:
        handle.write(ENTRY)
    print(len(ENTRY.encode("ascii")))


if __name__ == "__main__":
    main()
