import difflib
import filecmp
import os
import sys
from pathlib import Path

from odt2xml.convert import odt2xml, xml2odt

TEST_DIR = Path("tests/")


class dircmp(filecmp.dircmp):
    """
    Compare the content of dir1 and dir2. In contrast with filecmp.dircmp, this
    subclass compares the content of files with the same path.
    """

    def phase3(self):
        """
        Find out differences between common files.
        Ensure we are using content comparison with shallow=False.
        """
        fcomp = filecmp.cmpfiles(
            self.left, self.right, self.common_files, shallow=False
        )
        self.same_files, self.diff_files, self.funny_files = fcomp


def is_same(dir1, dir2):
    compared = dircmp(dir1, dir2)

    if compared.left_only or compared.right_only or compared.funny_files:
        print(f"Entries differ between {dir1} and {dir2}")
        print("Left only:", compared.left_only)
        print("Right only:", compared.right_only)
        print("Funny files:", compared.funny_files)
        return False

    for filename in compared.diff_files:
        file1 = os.path.join(dir1, filename)
        file2 = os.path.join(dir2, filename)

        print(f"\n=============== Diff of {filename} ===============")

        with (
            open(file1, "r", encoding="utf-8") as f1,
            open(file2, "r", encoding="utf-8") as f2,
        ):
            sys.stdout.writelines(
                difflib.unified_diff(
                    f1.readlines(),
                    f2.readlines(),
                    fromfile=file1,
                    tofile=file2,
                    color=True,  # ty: ignore[unknown-argument]
                )
            )

        print("==================================================")

    same = not compared.diff_files

    for subdir in compared.common_dirs:
        if not is_same(
            os.path.join(dir1, subdir),
            os.path.join(dir2, subdir),
        ):
            same = False

    return same


def test_odt2xml(tmp_path):
    odt2xml(TEST_DIR / "ReferenceFile.odt", tmp_path)
    Path(TEST_DIR / "ReferenceFile.odt.extracted/Configurations2").mkdir(
        parents=True, exist_ok=True
    )  # empy dirs cant be tracked with git
    assert is_same(
        TEST_DIR / "ReferenceFile.odt.extracted",
        f"{tmp_path}/ReferenceFile.odt.extracted",
    )


def test_xml2odt(tmp_path):
    xml2odt(TEST_DIR / "ReferenceFile.odt.extracted", tmp_path / "ReCompressed.odt")
    odt2xml(tmp_path / "ReCompressed.odt", tmp_path)
    Path(TEST_DIR / "ReferenceFile.odt.extracted/Configurations2").mkdir(
        parents=True, exist_ok=True
    )  # empy dirs cant be tracked with git

    assert is_same(
        TEST_DIR / "ReferenceFile.odt.extracted",
        tmp_path / "ReCompressed.odt.extracted",
    )
