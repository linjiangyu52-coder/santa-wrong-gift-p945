"""Santa's Funniest Excuse for the Wrong Gift.

Writes one funny line in English, Santa's excuse for delivering the
wrong gift, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import pathlib

LINE = (
    "Sorry, kiddo: Mrs. Claus hid my glasses in the cookie jar, "
    "so 'drone' became 'scone.' Ho ho ho — it's still warm."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
