"""Restart Required: the honest popup, one line, no presentation prop."""
import os
import sys

LINE = "Restart required: we replaced the tool you were using with one you never asked for, and 'Remind me later' just reschedules this ambush."
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
