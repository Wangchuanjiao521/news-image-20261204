import shutil
from pathlib import Path


HERE = Path(__file__).resolve().parent
DESTINATION = Path("/output/entry.png")
CANDIDATES = (HERE / "image.png", HERE / "entry.png")


def find_source() -> Path:
    for candidate in CANDIDATES:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("bundled image not found: expected image.png or entry.png")


def main() -> None:
    source = find_source()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, DESTINATION)
    if DESTINATION.stat().st_size != source.stat().st_size:
        raise OSError("copied image size does not match the bundled image")


if __name__ == "__main__":
    main()
