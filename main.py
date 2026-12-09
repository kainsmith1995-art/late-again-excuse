from pathlib import Path

EXCUSE = "I'm late because I left on time, but my GPS kept rerouting me through the consequences of my decisions."


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(
        EXCUSE,
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
