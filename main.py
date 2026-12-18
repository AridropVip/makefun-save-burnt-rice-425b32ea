import os

STEPS = """1. Off heat, don't stir: spoon the fluffy top into a bowl, leaving the scorched bottom behind.
2. Lay white bread on top, cover with a damp towel 5 minutes to absorb smoke, then discard it.
3. Fluff gently with a fork; serve at once, before steam turns it mushy."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STEPS)


if __name__ == "__main__":
    main()
