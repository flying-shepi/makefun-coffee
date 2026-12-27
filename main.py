"""make.fun coffee contest entry.

A polite, taped-to-the-machine note about the last two drops in the pot.
"""

import os

MAX_CHARS = 180

# Final: the job title and the first task now land in one clean turn.
MESSAGE = (
    "To whoever left exactly two drops in the pot: congratulations on your "
    "promotion to Coffee Director. Your first task is to make coffee. "
    "The team awaits your leadership."
)


def main():
    length = len(MESSAGE)
    if length > MAX_CHARS:
        raise ValueError(f"MESSAGE is {length} characters; limit is {MAX_CHARS}")
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must stay on one line")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(MESSAGE)


if __name__ == "__main__":
    main()
