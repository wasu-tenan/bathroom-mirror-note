"""Write one bathroom-mirror note to the output directory."""

import os

NOTE = (
    "Leo, 7:03 — dinosaur socks by the sink. "
    "Brush like T. rex is timing you, hero; extra grapes packed. Love, Dad"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(NOTE)


if __name__ == "__main__":
    main()
