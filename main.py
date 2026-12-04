"""Planet Earth v2.0 patch notes, in one line — a make.fun entry.

Writes the patch-note line to entry.txt.
"""
import os

TEXT = 'Earth v2.0: Resolved issue where the weekend loaded at 0.2x speed while Mondays ran at 3x; hotfix pending since 4.5 billion years ago.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
