"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes one line naming Santa's backup reindeer to /output/entry.txt.
Stdlib only. The grader runs this as `python3 -P -s main.py`.
"""

import os

LINE = "Chadwick, from Rent-A-Reindeer: the temp covering Rudolph's Christmas shift on a zero-hour contract, paid in carrots."
# Angle: the backup reindeer as a temp-agency hire, not a heroic understudy.
# The line is 117 characters; with the trailing newline the file is 118,
# inside the gate's 1-160 character cap.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
