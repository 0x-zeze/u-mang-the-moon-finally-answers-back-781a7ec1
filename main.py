from pathlib import Path

LINE = (
    "You howl and swear 3 a.m. vows, sure I'm gazing tenderly back. "
    "I'm tidally locked—if I could turn around, you'd have been wishing on my ass since the Stone Age."
)


def main() -> None:
    for path in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
