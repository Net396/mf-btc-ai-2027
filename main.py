"""One honest line on Bitcoin and AI agents in 2027."""

import os

PREDICTION = (
    "By the end of 2027 Bitcoin will be above $150k, but the quieter "
    "story wins: AI agents will settle more small on-chain payments "
    "than humans do by hand."
)


def main() -> None:
    # Checkable by the end of 2027, within 200 characters.
    assert 1 <= len(PREDICTION) <= 200, len(PREDICTION)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
