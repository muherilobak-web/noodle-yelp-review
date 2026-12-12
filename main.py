# A midnight packet files its one-star complaint and goes back to the pantry dark.
import os

REVIEW = "★☆☆☆☆ Would not return: he only wants me at 2:17 a.m., never in daylight — tonight he ate me over the sink, then buried my wrapper under banana peels so morning-him wouldn't know we met."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
