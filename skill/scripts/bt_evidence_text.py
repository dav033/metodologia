"""Secret filtering for persisted evidence and diagnostic excerpts."""

import sys


def safe_text(text: str) -> str:
    """Evidence, reasons and notes are stored in RUN.json (versioned) and quoted in later prompts, possibly to another
    provider: anything that looks like a secret is withheld."""
    try:
        import bt_learn
        if bt_learn._secret(text or ""):
            return "[withheld: the text looked like it contained a secret; refer to files instead]"
    except Exception as exc:  # noqa: BLE001 - fail closed if the secret detector is unavailable
        print(f"[task] secret filter unavailable ({type(exc).__name__}); text withheld", file=sys.stderr)
        return "[withheld: the secret filter could not run]" if text else text
    return text
