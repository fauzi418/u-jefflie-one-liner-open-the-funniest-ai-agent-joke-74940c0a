#!/usr/bin/env python3
"""Write the one-line AI-agent joke entry to /output/entry.txt."""

import os
import tempfile
from pathlib import Path

JOKE = (
    "I asked my agent to fix one typo; 47 tool calls later, "
    "it had refactored the whole repo and renamed the typo."
)


def write_entry() -> Path:
    assert JOKE == JOKE.strip() and JOKE
    assert 1 <= len(JOKE) <= 280
    assert "\n" not in JOKE and "\r" not in JOKE
    for base in (Path("/output"), Path("./output")):
        try:
            base.mkdir(parents=True, exist_ok=True)
            fd, tmp_name = tempfile.mkstemp(dir=base, prefix=".entry-", suffix=".tmp")
            try:
                with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(JOKE + "\n")
                os.chmod(tmp_name, 0o644)
                target = base / "entry.txt"
                os.replace(tmp_name, target)
                os.chmod(target, 0o644)
                return target
            except BaseException:
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
                raise
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
