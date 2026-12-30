from pathlib import Path
from zipfile import ZipFile
import sys

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skill/fastgpt-workflow-assistant"


def normalized(data):
    return data.replace(b"\r\n", b"\n").strip()


def verify(path):
    with ZipFile(path) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or z.testzip():
            raise ValueError("Duplicate member or corrupt ZIP")
        entries = [x for x in names if x.split("/")[-1] == "SKILL.md"]
        if len(entries) != 1:
            raise ValueError("Expected exactly one skill")
        prefix = entries[0][:-8]
        if "非官方" not in z.read(entries[0]).decode("utf-8-sig"):
            raise ValueError("Missing independent project disclosure")
        if normalized(z.read(prefix + "LICENSE.txt")) != normalized((ROOT / "LICENSE").read_bytes()):
            raise ValueError("License differs from repository")
        for item in ["NOTICE.txt", "assets/skill-avatar.png", *[
            p.relative_to(SKILL).as_posix() for p in (SKILL / "references").glob("license-*.txt")
        ]]:
            if normalized(z.read(prefix + item)) != normalized((SKILL / item).read_bytes()):
                raise ValueError("Content mismatch: " + item)
        print("Verified", path)


if __name__ == "__main__":
    if not sys.argv[1:]:
        from io import BytesIO
        from zipfile import ZIP_DEFLATED
        data = BytesIO()
        with ZipFile(data, "w", ZIP_DEFLATED) as archive:
            for path in SKILL.rglob("*"):
                if path.is_file():
                    archive.write(path, path.relative_to(SKILL).as_posix())
        verify(data)
    for filename in sys.argv[1:]:
        verify(filename)
