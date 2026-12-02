from pathlib import Path

from git import Repo

from odt2xml.convert import odt2xml


def main() -> int:
    repo = Repo(".", search_parent_directories=True)
    if repo.working_tree_dir is not None:
        root = Path(repo.working_tree_dir)
    else:
        return 1

    odt_files = [path for path in root.rglob("*.odt")]

    for odt_file in odt_files:
        odt2xml(odt_file, odt_file.parent)

        extracted_dir = Path(str(odt_file) + ".extracted")

        if extracted_dir.is_dir():
            relative_path = extracted_dir.relative_to(root)
            print(f"{relative_path = }")
            repo.index.add([str(relative_path)])

            print(f"Extracted and staged: {odt_file.name}")

    return 0


if __name__ == "__main__":
    main()
