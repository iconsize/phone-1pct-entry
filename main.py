# The phone at 1%, choosing its last words carefully.
# One text or the charger: it cannot have both.
import os
from pathlib import Path

# One funny line, under the 140-character limit.
TEXT = (
    "At 1%, I can send one text or find the charger, but not both, "
    "so tell Mom the map was a screenshotted rumor."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local test redirect the last words elsewhere.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Returning the path makes the __main__ printout useful in logs.
    return target


if __name__ == "__main__":
    # Deliver the last words and say where they landed.
    print(deliver())
