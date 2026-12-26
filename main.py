"""One Sentence: The Lie You Tell Yourself Every Morning."""

from pathlib import Path

ENTRY = "I tell myself today I'll answer that one email before coffee, then drink the coffee over the sink and mark the email unread again so it looks new."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
