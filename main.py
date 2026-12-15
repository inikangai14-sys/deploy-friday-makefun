"""Write the Friday-deploy one-liner to entry.txt (stdlib only)."""

import os

LINE = "I said 'quick Friday deploy' and my calendar quietly renamed Saturday 'staging'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
