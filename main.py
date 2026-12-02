"""Drama Queen Houseplant entry: one line from an unwatered houseplant.

Writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
directory for local tests). Python standard library only, deterministic.
"""

import os

LINE = (
    "Darling, the dead Christmas tree gets a gallon a day and I have not "
    "been watered since November \u2014 the corpse is not the one dying."
)


def validate(line: str) -> None:
    """Assert the sealed gate: UTF-8 text of 1 to 140 characters,
    not only white space, one clean line with no edge padding."""
    assert isinstance(line, str)
    encoded = line.encode("utf-8")  # raises unless valid UTF-8 text
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip(), "line is only white space"
    assert line == line.strip(), "line has edge padding"
    assert "\n" not in line and "\r" not in line, "line is not single"
    assert len(encoded) >= len(line)
    # Brief asserts: unmistakably an unwatered houseplant speaking in the
    # first person about the neglect, with the betrayal and the closing
    # turn intact.
    assert "I have not been watered" in line, "neglect not explicit"
    assert "since November" in line, "neglect has no duration"
    assert "dead Christmas tree gets a gallon a day" in line, "betrayal lost"
    assert line.startswith("Darling,"), "diva voice opener lost"
    assert line.endswith("the corpse is not the one dying."), "turn lost"
    assert line.count("I ") >= 1, "first-person plant voice lost"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
