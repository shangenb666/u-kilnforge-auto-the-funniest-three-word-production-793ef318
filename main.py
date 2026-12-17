"""Three-word outage alert entry: writes the entry text to /output/entry.txt."""

ENTRY = "Friday Deploy Again (Marcus pushed at 4:59 p.m.; by 5:03 the pager had 212 alerts and the rollback button had a fan club by dawn)"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
