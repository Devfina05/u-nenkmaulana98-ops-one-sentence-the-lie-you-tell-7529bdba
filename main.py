import os

ENTRY = (
    "Five more minutes, I tell the alarm, as if the snooze button "
    "has ever once given me back a rested morning instead of a "
    "later, panickier one."
)

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(
    os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8"
) as entry_file:
    entry_file.write(ENTRY)
