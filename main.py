"""Placard from 3026 entry: one deadpan museum sentence."""

LINE = (
    "Robot vacuum, c. 2026: this disc left its dock on a phone-app schedule, "
    "mapped chair legs, ate crumbs and stray socks, then reported its route "
    "to owners who named it, thanked it aloud, and denied it was a pet."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
