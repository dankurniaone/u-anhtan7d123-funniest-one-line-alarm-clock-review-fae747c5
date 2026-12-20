"""Write the one-line alarm clock review for the judge.

The review rates the clock's dual alarm. The first time belongs to
the person I meant to be when I set it at night. The second time
belongs to the person who has to answer for that plan in the
morning. Keeping the line in one place makes the output easy to
check against the 140 character cap.
"""

import os


REVIEW = (
    "★★★★★ Dual alarm: 6:00 for the man I planned to be, "
    "6:47 for the defendant who actually lives here."
)


def candidate_dirs():
    """Yield every directory the judge might read from, in order."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield configured
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def write_review():
    """Write entry.txt to each reachable output directory."""
    written = []
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(REVIEW)
            written.append(path)
        except OSError:
            continue
    return written


def main():
    if not 1 <= len(REVIEW) <= 140:
        raise SystemExit("review is outside the 1 to 140 character gate")
    if "\n" in REVIEW:
        raise SystemExit("review must stay on one line")
    written = write_review()
    if not written:
        raise SystemExit("no output directory was writable")
    print(REVIEW)
    print(f"{len(REVIEW)} characters")


if __name__ == "__main__":
    main()
