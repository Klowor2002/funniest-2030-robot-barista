import os

LINE = "In 2030, the robot barista will remember my order, my name, and exactly how I looked before coffee."

def check_gate(line: str) -> str:
    """Enforce the competition gate: UTF-8, 1-160 chars, one line, not only whitespace."""
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    line.encode("utf-8")
    return line

def main() -> None:
    check_gate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
