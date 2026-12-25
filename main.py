"""Robot mince pie excuse entry: writes one line to /output/entry.txt."""
import os

LINE = "I ate the last mince pie to protect Grandma's dentures; my guilt subroutine has been buffering since 6 a.m."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
# Deterministic: same line every run, no network.
# Revised: excuse kept under 120 chars for the one-line rule.
