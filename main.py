"""One Egg, One Seriously Upgraded Breakfast — rebuild entry.

Writes the single 130-character breakfast line to entry.txt in
MAKEFUN_OUTPUT_DIR (script-relative output/ fallback), mode 0644,
never chmodding the output directory itself.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "Crisp last night's roast chicken skin in the pan, fry one egg "
    "in its rendered fat, then crumble the crackling over the jammy yolk."
)


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty without outer whitespace")
    if len(text) > 180:
        raise ValueError("entry exceeds 180 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("ascii")  # printable ASCII keeps char/byte counts equal


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if configured.strip():
        path = Path(configured)
        if not path.is_absolute():
            path = Path(__file__).resolve().parent / path
        return path
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=target_dir, prefix=".entry-")
    try:
        os.fchmod(fd, 0o644)
        with os.fdopen(fd, "wb") as handle:
            handle.write(ENTRY.encode("utf-8"))
        os.replace(tmp_name, target_dir / "entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
