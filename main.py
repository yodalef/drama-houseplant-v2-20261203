# Entry for "Drama Queen Houseplant" — a make.fun one-liner (revision).
import os

TEXT = "Day nine without water. I've drafted my will in fallen leaves and auditioned the cactus as my understudy. You still water the plastic fern."
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "the complaint must not be empty"
    assert len(text) <= LIMIT, "the complaint is over the 140 character limit"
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
