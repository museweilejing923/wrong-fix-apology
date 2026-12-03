"""Wrong-fix apology: certain it fixed the bug, it fixed the typo instead."""
import os, sys
ENTRY = "Sorry — I was certain I'd fixed the bug. I fixed the typo in its error message instead; the bug now fails in perfect spelling."
MAX_LEN = 200
OPENING = "Sorry"
REQUIRED_PARTS = ("I was certain I'd fixed the bug", "fails in perfect spelling")
EXPECTED = (ENTRY + "\n").encode("utf-8")
OUTPUT_NAME = "entry.txt"
def reject(message):
    """Stop with a clear reason on stderr and a failing exit code."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the apology fits the gate shape."""
    if line.strip() == "": reject("apology is blank")
    if line != line.strip(): reject("apology carries edge whitespace")
    if len(line) > MAX_LEN: reject(f"apology runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("apology carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("apology is not encodable as UTF-8")
def validate_voice(line):
    """Check the agent owns its confident wrong fix."""
    if not line.startswith(OPENING): reject(f"apology must open with {OPENING}")
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"apology must keep {part}")
    if not line.endswith("."): reject("apology must close with a period")
def check_entry(line):
    """Run every apology check in order."""
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
