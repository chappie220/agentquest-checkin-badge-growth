"""Generate the one-sentence AgentQuest growth entry for /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240

SENTENCE = (
    "Let AgentQuest users pin a target badge on their profile with a daily "
    "check-in counter that becomes a mint button when complete, so visible "
    "progress brings them back each day to check in, mint the badge, and "
    "pin another."
)


def validate_entry(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Entry must not be empty or whitespace only.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single line.")
    if not (1 <= len(cleaned) <= MAX_CHARS):
        raise ValueError(f"Entry length must be 1..{MAX_CHARS} chars, got {len(cleaned)}")
    if not cleaned.endswith((".", "!", "?")):
        raise ValueError("Entry must end with sentence-ending punctuation.")
    if ". " in cleaned or "! " in cleaned or "? " in cleaned:
        raise ValueError("Entry must be a single sentence.")
    return cleaned


def main() -> None:
    entry = validate_entry(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
