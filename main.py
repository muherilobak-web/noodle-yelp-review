# A noodle packet files its one-star review of a 2 a.m. life choice.
import os
import stat

REVIEW = (
    "★☆☆☆☆ 2:13 a.m.: I watched him, still in his work shirt, set three "
    "alarms for 7 and call it 'getting serious about mornings' — then he "
    "boiled me while googling 'why am I always tired.'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
