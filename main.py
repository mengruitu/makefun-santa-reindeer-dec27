import os
from pathlib import Path


ENTRY = (
    "Encore is Santa’s backup reindeer. Last Christmas, one kid clapped "
    "and Encore landed on the same roof 14 times."
)


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")
