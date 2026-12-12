import os
LINE = 'Your session has expired. Please log in again to continue staring at the work you were doing five seconds ago, now locked behind a password you definitely remember.'
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
if __name__ == "__main__":
    main()
