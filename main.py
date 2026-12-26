"""Meeting nap line: one wake-up excuse, written deterministically."""

import os

# The slide number keeps the nodding gag anchored in this meeting.
nap_excuse_line = (
    "Sorry — I was nodding yes to slide 47 so enthusiastically my "
    "forehead went down to sign the minutes."
)


def write_nap_excuse() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(nap_excuse_line)


if __name__ == "__main__":
    write_nap_excuse()
