"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one sentence (1-140 chars) predicting/roasting what AI does to a
specific job by 2027, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = "By 2027, your boss's only job will be forwarding emails an AI wrote and taking credit for replies it already drafted."

if __name__ == "__main__":
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote", path, len(LINE), "chars")
    print(LINE)
