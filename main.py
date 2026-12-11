"""The honest restart popup, written out one piece at a time.

The popup is a single line of at most 199 characters: a "Restart Required
to Install Updates" notification that lands exactly when the user has 40
unsaved tabs open. The program's only job is to put that line, byte for
byte, into /output/entry.txt so the judge can read it.
"""

import os

# The popup is assembled from its beats so each joke lands in order:
# the demand, the stakes, the punchline about the update itself, and
# the two buttons the user wishes were honest.
_POPUP_HEAD = "Restart required to install updates."
_POPUP_STAKES = (
    "Your 40 unsaved tabs \u2014 the invoice, the 2:47 a.m. draft, "
    "the one googling 'recover unsaved tabs' \u2014 won't survive."
)
_POPUP_PUNCHLINE = "We moved one icon."
_POPUP_BUTTONS = "[Restart now] [Cry later]"

# Joined line: 195 characters, inside the 1-199 gate.
POPUP_LINE = " ".join(
    [_POPUP_HEAD, _POPUP_STAKES, _POPUP_PUNCHLINE, _POPUP_BUTTONS]
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def _empty_output_folder() -> None:
    """Remove every file inside the output folder; keep the folder."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)


def emit_popup() -> str:
    """Write the popup line to /output/entry.txt (mode 0644)."""
    _empty_output_folder()
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(POPUP_LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return POPUP_LINE


if __name__ == "__main__":
    emit_popup()
