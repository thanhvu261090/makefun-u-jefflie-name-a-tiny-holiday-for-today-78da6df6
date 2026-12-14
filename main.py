"""Borrowed Sunbeam Day — one tiny holiday, 132 characters."""

import os

ENTRY = (
    "Borrowed Sunbeam Day: drag your chair into the one warm patch of light, "
    "sit five minutes doing nothing, and wave back at the window."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
