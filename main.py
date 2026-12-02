"""Copy the programmer horoscope to the competition output directory."""

import os
from pathlib import Path

# The grader may launch this script from another working directory.
source = Path(__file__).resolve().parent / "line.txt"
directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
directory.mkdir(parents=True, exist_ok=True)
entry = directory / "entry.txt"
# Preserve the original UTF-8 bytes, including the final newline.
entry.write_bytes(source.read_bytes())
entry.chmod(0o644)
