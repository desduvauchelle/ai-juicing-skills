"""Build one ZIP per skill and one extractable collection ZIP."""

from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"


def write_zip(output, folders, archive_root):
    with ZipFile(output, "w") as archive:
        for folder in folders:
            # ZipInfo uses a fixed timestamp. Sorted paths and stored bytes make rebuilds reproducible.
            directory = ZipInfo(folder.relative_to(archive_root).as_posix() + "/")
            directory.create_system = 3
            directory.external_attr = (0o40755 << 16) | 0x10
            archive.writestr(directory, b"")
            for source in sorted(folder.rglob("*")):
                relative = source.relative_to(archive_root)
                if source.is_file() and not any(part.startswith(".") for part in relative.parts):
                    member = ZipInfo(relative.as_posix())
                    member.create_system = 3
                    member.external_attr = 0o100644 << 16
                    archive.writestr(member, source.read_bytes())


def main():
    folders = sorted(
        folder for folder in SKILLS.iterdir()
        if folder.is_dir() and (folder / "SKILL.md").is_file()
    )
    if not folders:
        raise SystemExit("No skill folders containing SKILL.md were found.")
    if any(folder.name == "ai-juicing-skills-all" for folder in folders):
        raise SystemExit("The skill name ai-juicing-skills-all is reserved for the collection ZIP.")

    DIST.mkdir(exist_ok=True)
    for folder in folders:
        write_zip(DIST / f"{folder.name}.zip", [folder], SKILLS)
    write_zip(DIST / "ai-juicing-skills-all.zip", folders, ROOT)


if __name__ == "__main__":
    main()
