"""Fridge light, 3:04 a.m.: one line, witnessed."""

import os

# The scene, as the light saw it: a named leftover, the excuse whispered
# mid-bite, who gets blamed at breakfast, and why that blame cannot stand.
SCENE = {
    "time": "3:04 a.m.",
    "leftover": "Maya's tiramisu",
    "utensil": "one chopstick",
    "excuse": "the corner was collapsing anyway",
    "blamed": "Leo",
    "turn": "he's six and needs a stool",
}


def compose(scene):
    line = (
        f"{scene['time']} I lit you eating {scene['leftover']} "
        f"with {scene['utensil']}: '{scene['excuse']}.' "
        f"You'll blame {scene['blamed']} at breakfast; {scene['turn']}."
    )
    assert line == line.strip(), "no padding around the witnessed line"
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, cap is 160"
    assert scene["time"] in line and scene["blamed"] in line
    return line


def main():
    line = compose(SCENE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local run outside the grader sandbox: keep the same bytes beside us.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
