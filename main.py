"""The One Reply That Ends Any Group-Chat Argument — writes one message to /output/entry.txt."""

import os

ENTRY = (
    "Official ruling: the next person to argue must deliver their point "
    "as a dramatic movie-trailer voice note."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


# Entry point: write the ruling exactly as judged.
if __name__ == "__main__":
    main()
