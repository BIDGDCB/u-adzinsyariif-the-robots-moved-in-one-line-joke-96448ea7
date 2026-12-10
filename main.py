"""A one-line joke about the quiet robot takeover."""

from pathlib import Path

LINE = (
    "Nobody invaded: the fridge orders milk, the vacuum holds "
    "grudges against crumbs, and my car now commutes without me "
    "because I was slowing the route down."
)
LIMIT = 240


def render() -> str:
    text = " ".join(LINE.split())
    assert 0 < len(text) <= LIMIT, len(text)
    assert "\n" not in text
    return text + "\n"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
