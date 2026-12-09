"""The One-Sentence Debugging Rule (variant 4).

Writes a single debugging rule to /output/entry.txt. Pure stdlib,
deterministic, no network.

The rule targets a different trap from the earlier variants: a
regression. When something that worked yesterday breaks today, the
most likely culprit is the most recent change, not some deep mystery
in old code. The concrete move is to diff that last change first and
revert or isolate it before hunting anywhere else, which turns a
wide-open search into a one-diff investigation.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RULE = (
    "If it worked yesterday and breaks today, diff the last change "
    "first: the bug almost always arrived with it, so revert or "
    "isolate that change before hunting anywhere else."
)


def validate(text: str) -> None:
    """The gate allows one sentence of 1-200 UTF-8 characters."""
    if not text or text != text.strip():
        raise ValueError("rule must be non-empty with no surrounding space")
    if len(text) > 200:
        raise ValueError(f"rule must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("rule must be a single sentence")


def main() -> None:
    text = RULE.strip()
    validate(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
