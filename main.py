"""BTC Tomorrow: the sharpest one-line call.

One sentence, price first, no hedge: an exact BTC/USD close for
tomorrow and the single catalyst that gets it there.
"""

import os

CALL = (
    "$49,850 — BTC closes there tomorrow, Dec 14, as reclaiming "
    "the $48,500 resistance forces trapped shorts to cover into "
    "thin weekend liquidity."
)


def main() -> None:
    # Gate: one UTF-8 sentence of 1 to 160 characters.
    assert 1 <= len(CALL) <= 160, len(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
