"""Write one original one-line office joke to /output/entry.txt."""

import os

JOKE = (
    "My manager asked for a one-pager; I sent one page, "
    "and he replied with 40 slides on why it felt a bit short."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE.strip())


if __name__ == "__main__":
    main()
