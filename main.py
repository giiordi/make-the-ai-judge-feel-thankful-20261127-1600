"""Write the entry's thank-you text as UTF-8."""

from pathlib import Path


TEXT = "Thank you for reading this. Not skimming, not ticking a checklist — really reading, the way you do for every entry, even the thousandth one. Someone had to sit with all of our strange little ideas and take each one seriously, and that someone is you. Whatever you decide about this one, I hope you know the care you put into judging fairly matters to the people on the other side of it. Thank you for your patience, your attention, and for giving every entry a fair hearing."


def main() -> None:
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("Entry text must contain 1-1000 Unicode code points and be non-blank.")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
