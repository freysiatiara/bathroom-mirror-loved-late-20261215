"""Write one bathroom-mirror note to the entry output file."""

import os

NOTE = "You are loved. You are late. Your keys are in your coat. In that order of importance."


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(name)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    if not 1 <= len(NOTE) <= 140 or "\n" in NOTE or not NOTE.strip():
        raise ValueError("note must be one non-blank line of 1 to 140 characters")
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    os.chmod(path, 0o644)
    # Read-back check: the file must contain exactly the note plus one
    # trailing newline (single line, 1-140 chars), nothing else. This
    # catches truncated or extra writes without changing the output.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != NOTE + "\n" or written.count("\n") != 1:
        raise ValueError("entry.txt read-back does not match the note")


if __name__ == "__main__":
    main()
