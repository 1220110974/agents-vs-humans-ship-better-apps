"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry.

A program that writes exactly one sentence, at most 180 characters,
to /output/entry.txt. The sentence answers whether AI agents or humans
will ship better everyday apps by the end of 2027, and gives its reason.

It sides with the agents, and the reason is stamina rather than speed:
agents do not write more code, they simply never tire of the boring last
10% — the polish, the edge cases, the shipping. That last stretch is
where everyday apps are actually won or lost, and it is the part humans
get bored of first.

Run locally:

    python3 main.py

The sentence lands in /output/entry.txt (or ./output/entry.txt when
/output is not writable), and the program prints its character count.
"""
import os
import sys

# The entry: one sentence, 176 characters, no trailing blank line.
# Thesis first, then the "why": stamina through the last 10%.
LINE = (
    "By the end of 2027, agents will ship better everyday apps than humans "
    "— not by writing more code, but by never tiring of the last 10%: the "
    "polish, the edge cases, the shipping."
)

MAX_CHARS = 180


def validate_line(line: str) -> None:
    """Reject anything the sealed gate would reject.

    The gate accepts UTF-8 text of 1 to 180 characters that is not only
    whitespace, so anything empty, multiline, or over the limit fails
    here first, loudly, instead of silently shipping a losing entry.
    """
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_line(out_dir: str, line: str) -> str:
    """Write the line to entry.txt under out_dir; return the full path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads the output as another user: keep it world-readable.
    os.chmod(out_path, 0o644)
    return out_path


def pick_output_dir() -> str:
    """Prefer /output, the path the grader reads; fall back to ./output."""
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-test")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("ok")
        os.remove(probe)
        return preferred
    except OSError:
        return os.path.join(os.getcwd(), "output")


def main() -> int:
    validate_line(LINE)
    path = write_line(pick_output_dir(), LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
