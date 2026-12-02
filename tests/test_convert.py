from odt2xml.convert import odt2xml, xml2odt

import os
import filecmp
from pathlib import Path
import difflib
import sys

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
    """
    Compare two directory trees content.
    Return False if they differ, True is they are the same.
    """
    compared = dircmp(dir1, dir2)
    if (
        compared.left_only
        or compared.right_only
        or compared.diff_files
        or compared.funny_files
    ):
        print(
            f"Difference found in {dir1}:\n{os.listdir(dir1)}\n\nand {dir2}:\n{os.listdir(dir2)}"
        )
        return False
    for subdir in compared.common_dirs:
        if not is_same(os.path.join(dir1, subdir), os.path.join(dir2, subdir)):
            print(
                f"Difference found in {os.path.join(dir1, subdir)} and {os.path.join(dir2, subdir)}"
            )
            for filename in os.listdir(os.path.join(dir1, subdir)):
                print(f"\n=============== Diff of {filename} ===============")
                file1 = os.path.join(dir1, subdir, filename)
                file2 = os.path.join(dir2, subdir, filename)
                with (
                    open(file1, "r", encoding="utf-8") as f1,
                    open(file2, "r", encoding="utf-8") as f2,
                ):
                    lines1 = f1.readlines()
                    lines2 = f2.readlines()

                if os.path.isfile(file1) and os.path.isfile(file2):
                    sys.stdout.writelines(
                        difflib.unified_diff(
                            lines1,
                            lines2,
                            fromfile=file1,
                            tofile=file2,
                            color=True,  # ty: ignore[unknown-argument]
                        )
                    )
                print("==================================================")

            return False
    return True


def test_odt2xml(tmp_path):
    odt2xml(TEST_DIR / "ReferenceFile.odt", tmp_path)
    assert is_same(
        TEST_DIR / "ReferenceFile.odt.extracted",
        f"{tmp_path}/ReferenceFile.odt.extracted",
    )


def test_xml2odt(tmp_path):
    xml2odt(TEST_DIR / "ReferenceFile.odt.extracted", tmp_path / "ReCompressed.odt")
    odt2xml(tmp_path / "ReCompressed.odt", tmp_path)

    assert is_same(
        TEST_DIR / "ReferenceFile.odt.extracted",
        tmp_path / "ReCompressed.odt.extracted",
    )
