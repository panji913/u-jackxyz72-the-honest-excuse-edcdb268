"""The Honest Excuse: one line for a boss, after a missed deadline."""

import os


def excuse() -> str:
    # The confession has to stay small and specific: the work was
    # "done" mentally days ago, which felt so much like progress
    # that actually typing it kept getting postponed.
    return (
        "Sorry it's late, boss: I solved it in my head on Monday and "
        "felt so relieved I celebrated by not typing it — turns out "
        "my brain has no Save button, and Friday found the file empty."
    )


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(excuse() + "\n")


if __name__ == "__main__":
    main()
