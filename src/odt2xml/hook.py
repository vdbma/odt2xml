import os
import subprocess
from pathlib import Path

from git import Repo

from odt2xml.convert import odt2xml, xml2odt

ONE_HUNDRED_KB = 1024 * 100

ENV = os.environ.copy()
ENV["GIT_TERMINAL_PROMPT"] = "0"
ENV["GIT_PAGER"] = "cat"
ENV["GIT_EDITOR"] = "true"
ENV["GIT_OPTIONAL_LOCKS"] = "0"


def main() -> int:
    repo = Repo(".", search_parent_directories=True)
    if repo.working_tree_dir is not None:
        root = Path(repo.working_tree_dir)
    else:
        return 1

    odt_files = [path for path in root.rglob("*.odt")]

    for odt_file in odt_files:
        created_files = odt2xml(odt_file, odt_file.parent, verbose=True)

        for file in created_files:
            relative_path = file.relative_to(root)
            if (
                str(relative_path.parent).endswith("Pictures")
                and os.path.getsize(relative_path) > ONE_HUNDRED_KB
            ):
                subprocess.run(
                    f"git lfs track {relative_path}".split(" "), check=True, env=ENV
                )
                subprocess.run(
                    f"git add {root}/.gitattributes".split(" "), check=True, env=ENV
                )
            subprocess.run(f"git add {relative_path}".split(" "), check=True, env=ENV)

        print(f"Extracted and staged: {odt_file.name}")
    print("ODT2XML HOOK FINISHED", flush=True)
    return 0


def recompress_all() -> int:
    repo = Repo(".", search_parent_directories=True)
    if repo.working_tree_dir is not None:
        root = Path(repo.working_tree_dir)
    else:
        return 1

    odt_files_dirs = [path for path in root.rglob("*.extracted") if os.path.isdir(path)]

    for odt_file_dir in odt_files_dirs:
        xml2odt(odt_file_dir, Path(odt_file_dir.stem), verbose=True)

        print(f"Recompressed: {odt_file_dir.stem}")

    return 0


if __name__ == "__main__":
    main()
