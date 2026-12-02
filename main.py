# Entry for "One-Star Reviews of Planet Earth" — a make.fun one-liner.
import os

TEXT = "★☆☆☆☆ — Gravity works perfectly until you drop your phone face-down, and the 'seasons' update keeps removing daylight without asking."
LIMIT = 159


def entry() -> str:
    text = TEXT.strip()
    assert text, "planet review must not be empty"
    assert len(text) <= LIMIT, "planet review is over the 159 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
