"""Cat Hotel Review entry copier.

Reads the one-line cat hotel review from entry.txt shipped in this
repository and writes it byte-identical to the output directory the
grader provides, so the judge sees exactly the reviewed text.

Standard library only: the grading server has no third-party packages.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 159


def validate_entry(data: bytes) -> str:
    """Decode and gate-check the entry text.

    Returns the decoded text on success. Raises ValueError with a
    specific message when the text fails the competition gate: it must
    be UTF-8 text of 1 to MAX_ENTRY_LENGTH characters, not only
    white space.
    """
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("entry.txt is not valid UTF-8 text")
    if not text:
        raise ValueError("entry.txt is empty (gate needs 1 to 159 characters)")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry.txt is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH}-character gate"
        )
    if not text.strip():
        raise ValueError("entry.txt is only white space")
    return text


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    try:
        data = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1

    try:
        validate_entry(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(output_dir) / "entry.txt"
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
    except OSError as exc:
        print(f"error: cannot write {destination}: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
