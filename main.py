#!/usr/bin/env python3
"""Write the tiny-holiday entry to entry.txt.

Output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Atomic write (temp file + rename), mode 0644, stdlib only.
Gate: 1-140 characters.
"""

import os
import tempfile

TEXT = (
    "Mitten Reunion Day: find your lone mitten, pair it with its bravest "
    "almost-match, and wear the odd couple out proudly today."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise ValueError("entry outside gate")
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(TEXT + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
