from pathlib import Path

ENTRY = (
    "In my defense, I'm a $7 panic-buy built for polite vertical rain, "
    "not sideways gusts with a personal vendetta; "
    "flipping inside out was my resignation letter."
)


def main() -> None:
    if len(ENTRY) > 200:
        raise ValueError(f"Entry exceeds 200 characters: {len(ENTRY)}")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
