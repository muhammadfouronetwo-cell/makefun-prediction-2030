# Entry for make.fun bounty u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.
# Brief: one funny, realistic, wholesome 2030 prediction, max 160 chars.
# Reviewed 17 Dec submit run: entry text unchanged, gate re-verified locally.
import os

ENTRY = (
    "In 2030, the robot barista knows my order, my bus drives itself, "
    "and I'm still saying 'you're on mute' in every meeting."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Gate: one unpadded line, 1..160 characters, wholesome plain text."""
    assert entry == entry.strip() and entry, "entry must be non-empty, unpadded"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert "  " not in entry, "no double spaces"
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert "2030" in entry, "prediction must name 2030"
    entry.encode("utf-8")
    return entry


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {OUTPUT_PATH} ({len(text)}/{MAX_CHARS} chars): {text}")


if __name__ == "__main__":
    main()
