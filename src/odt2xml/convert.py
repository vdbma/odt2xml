import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile


def odt2xml(
    odtfile: Path,
    output_dir: Path,
    passed_extraction_dir_name: str | None = None,
    *,
    verbose: bool = False,
) -> list[Path]:
    if passed_extraction_dir_name is None:
        extraction_dir_name = output_dir / (odtfile.name + ".extracted")
    else:
        extraction_dir_name = output_dir / passed_extraction_dir_name

    if not os.path.exists(extraction_dir_name):
        extraction_dir_name.mkdir(parents=True, exist_ok=True)
    if verbose:
        print(f"Extracting {odtfile} to {extraction_dir_name}...........")

    with ZipFile(odtfile, "r") as myzip:
        myzip.extractall(path=extraction_dir_name)
    path_list = []

    for root, _dirs, files in os.walk(extraction_dir_name):
        for file in files:
            path_list.append(Path(root) / file)
            if file.endswith(".xml"):
                linted_xml = subprocess.run(
                    f"xmllint --format {Path(root) / file} --output {Path(root) / file}".split(
                        " "
                    ),
                    check=True,
                )
                if linted_xml.returncode:
                    raise RuntimeError(
                        f"xmllint failed with message:\n{linted_xml.stderr}"
                    )
    if verbose:
        print("Extraction done!")
    return path_list


def xml2odt(xml_files_root: Path, odtfile: Path, verbose: bool = False) -> None:
    if verbose:
        print(f"Creating {odtfile} from {xml_files_root}...........")

    if not xml_files_root.exists():
        raise FileNotFoundError(f"Directory {xml_files_root} not found.")

    tmp_dir = tempfile.mkdtemp()
    shutil.copytree(xml_files_root, tmp_dir, dirs_exist_ok=True)

    with ZipFile(str(odtfile), "w") as myzip:
        for root, dirs, files in os.walk(tmp_dir):
            for directory in dirs:
                # this is required to copy empty dirs
                dirpath = Path(root) / directory
                myzip.write(
                    dirpath, arcname=dirpath.relative_to(tmp_dir).as_posix() + "/"
                )
            for file in files:
                filepath = Path(root) / file
                if file.endswith(".xml"):
                    linted_xml = subprocess.run(
                        f"xmllint --noblanks {Path(root) / file}".split(" "),
                        capture_output=True,
                        text=True,
                        check=True,
                    )
                    if linted_xml.returncode:
                        raise RuntimeError(
                            f"xmllint failed with message:\n{linted_xml.stderr}"
                        )
                    formatted_xml = linted_xml.stdout.replace("\n", "")
                    myzip.writestr(
                        filepath.relative_to(tmp_dir).as_posix(), formatted_xml
                    )
                else:
                    myzip.write(
                        filepath, arcname=filepath.relative_to(tmp_dir).as_posix()
                    )

    if verbose:
        print("Creation done!")
