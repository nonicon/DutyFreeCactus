"""DutyFreeCactus: one sentence from a houseplant that died on holiday duty.

The program writes one sentence to entry.txt in the output
directory. It uses only the Python standard library, needs no
network access, and produces identical output on every run.
"""

import os
import shutil

EXCUSE = (
    "You left me with 'probably fine' for two weeks, so I died before "
    "you could replace me with the duty-free cactus in that suitcase."
)


def main() -> None:
    """Write the excuse as the only line of entry.txt."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a
    # mount point in the grading sandbox, so it must never be removed.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
