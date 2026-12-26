"""One Sentence: The Lie You Tell Yourself Every Morning."""

from pathlib import Path

ENTRY = "I tell myself today I'll answer that one email before coffee, then drink the coffee over the sink and mark the email unread again so it looks new."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 240


def validate(text: str) -> str:
    """Enforce the gate: 1-240 UTF-8 characters, one sentence, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    # Exactly one sentence-ending mark, at the very end.
    if text[-1] not in ".!?" or sum(text.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be a single sentence")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
