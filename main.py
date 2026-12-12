"""Write the Your Session Has Expired one-liner to /output/entry.txt."""
import os

ENTRY_LINE = "Your session has expired. Please log in again to continue staring at the work you were doing five seconds ago, now locked behind a password you definitely remember."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(ENTRY_LINE) <= 199, "entry must be 1 to 199 characters"
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
