import os

TEXT = (
    "Spread mayo on sourdough, layer sharp cheddar and gruyere with a whisper "
    "of Dijon, cook low three minutes per side under a lid, rest one minute, "
    "then slice diagonally for the longest pull."
)


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 200
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
