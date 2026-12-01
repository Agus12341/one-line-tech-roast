import os

TEXT = (
    "ChatGPT wrote my cover letter in 0.4 seconds flat, then made me "
    "pick out nine traffic lights to prove the robot in this chat "
    "was me."
)


def main() -> None:
    # Gate: a single line of 1 to 200 characters, not only whitespace.
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} code points"
    assert TEXT.strip(), "entry is only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
