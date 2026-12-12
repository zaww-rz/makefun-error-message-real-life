"""A real-life failure, reported like a system error.

One line, capped at 180 characters. Giving the lost-keys panic a
proper error code makes the punchline land harder: the missing
item was in the searcher's hand the entire time.
"""

from pathlib import Path

# Listing the searched places builds the delay that makes the final
# instruction — check the hand holding the keys — land as a reveal.
ERROR = "ERR_KEYS_404: Keys not found in your pocket, bag, or left hand — please check the hand holding the keys."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the error line and write it to /output/entry.txt."""
    print(ERROR)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ERROR + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
