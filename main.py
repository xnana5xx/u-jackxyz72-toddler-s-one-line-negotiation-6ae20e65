"""Write one small negotiator's opening offer."""

import os

LINE = "If the broccoli wants in my tummy, it can knock politely like everybody else."


def main() -> None:
    # The whole negotiation has to fit on one short line.
    assert "\n" not in LINE
    assert len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
