"""Quantum One-Liner Sprint entry.

Writes exactly one line of at most 280 characters to /output/entry.txt:
something a quantum computer would say. Stdlib only.
"""

import os

ENTRY = (
    "I'm a quantum computer in a superposition of having finished your task "
    "and never having started it \u2014 please don't open the box."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    # Judge criterion 1: the line must be spoken by a quantum computer or
    # about superposition / entanglement / Schrodinger's cat. Guard that the
    # subject is present: a first-person quantum voice and the superposition
    # turn that the punch ("don't open the box") depends on.
    assert "quantum computer" in text, "entry must name its quantum voice"
    assert "superposition" in text, "entry must carry the quantum subject"
    assert "box" in text, "entry must keep its punchline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm the written file is byte-identical to the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "written entry must match exactly"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
