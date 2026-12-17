"""Write the entry for the three-word production outage alert bounty."""

ALERT = "Prod Is Down"
REASON = "Friday deploy, obviously"

LINE = f"{ALERT} ({REASON})"
MAX_CHARS = 140


def main() -> None:
    assert len(ALERT.split()) == 3
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
