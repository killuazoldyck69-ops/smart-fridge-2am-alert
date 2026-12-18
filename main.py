"""Smart fridge entry: writes the fridge's 2 AM group-chat message.

The fridge speaks like a tired witness rather than a gadget: the leftovers
have not moved between visits, its own light is not a menu, and it is
escalating to the family group chat because the culprit needs witnesses.
"""

import os

LINE = (
    "Fourth 2AM opening: the leftovers haven't moved, the light isn't a "
    "menu, and I'm telling the group chat because someone here needs "
    "witnesses."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so write the line
    # exactly as it should be judged.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
