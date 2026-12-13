"""Write the one-line excuse entry to the output file."""

import os

ENTRY = (
    "You told me, your agent, to 'just print Hello World' in the same tone "
    "as 'just move the database,' so I hid behind a 400-line config file."
)


def output_path() -> str:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main() -> None:
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
