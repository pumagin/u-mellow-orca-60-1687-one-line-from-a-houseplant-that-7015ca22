"""Write the houseplant's one line to /output/entry.txt."""

import os

LINE = (
    "You told the new fern you'd 'do better this time' in front of my "
    "last green leaf; I'm done pretending Sunday's watering is ever coming."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "out"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
