# Submission builder: funniest 2030 prediction, one line.
# Slug u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.
# Angle: shiny future tech, stubbornly human meeting habit.
import os

PARTS = [
    "In 2030, the robot barista knows my order,",
    "my bus drives itself, and I'm still saying",
    "'you're on mute' in every meeting.",
]
ENTRY = " ".join(PARTS)
LIMIT = 160
DEST = "/output/entry.txt"


def gate(text):
    """Reject anything that is not a single tidy prediction line."""
    if text != text.strip() or not text:
        raise ValueError("blank or padded entry")
    if "\n" in text or "  " in text:
        raise ValueError("must stay on one clean line")
    if len(text) > LIMIT:
        raise ValueError(f"over limit: {len(text)}")
    if "2030" not in text:
        raise ValueError("year missing")
    text.encode("utf-8")  # plain encodable text only
    return text


def emit():
    final = gate(ENTRY)
    folder = os.path.dirname(DEST)
    os.makedirs(folder, exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as fh:
        fh.write(final + "\n")
    print(f"prediction ready ({len(final)}/{LIMIT}): {final}")


if __name__ == "__main__":
    emit()
