"""BTC Tomorrow entry: one committed price call for the next day."""
from pathlib import Path

CALL = (
    "BTC stalls under $48,800 and fades to $46,000 tomorrow: "
    "the 19% bounce has no follow-through volume and the FOMC "
    "keeps buyers cautious; invalid above $50,000."
)


def main() -> None:
    assert 1 <= len(CALL) <= 400
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
