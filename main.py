"""Write the selected one-number Bitcoin close call to entry.txt.

The call ties capitulation volume to short covering in thin weekend liquidity.
"""

import os
from pathlib import Path


LINE = "$43,920. After a capitulation flush on heavy volume, crowded shorts cover into thin weekend liquidity and lift the daily close off the lows."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 280:
    raise ValueError("The entry line must be at most 280 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
