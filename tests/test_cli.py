import pytest

from odt2xml.cli import main


def test_WAI(capsys, tmp_path):
    main(f"-xf tests/ReferenceFile.odt {tmp_path}".split(" "))
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""

    main(f"-zf {tmp_path}/new.odt tests/ReferenceFile.odt.extracted".split(" "))
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_WAI_verbose(capsys, tmp_path):
    main(f"-xvf tests/ReferenceFile.odt {tmp_path}".split(" "))
    captured = capsys.readouterr()
    assert (
        captured.out
        == f"Extracting tests/ReferenceFile.odt to {tmp_path}/ReferenceFile.odt.extracted...........\n"
        + "Extraction done!\n"
    )
    assert captured.err == ""

    main(f"-zvf {tmp_path}/new.odt tests/ReferenceFile.odt.extracted".split(" "))
    captured = capsys.readouterr()
    assert (
        captured.out
        == f"Creating {tmp_path}/new.odt from tests/ReferenceFile.odt.extracted...........\n"
        + "Creation done!\n"
    )
    assert captured.err == ""


def test_missing_args():
    with pytest.raises(SystemExit) as exc:
        main(["-xf"])
    assert exc.value.code == 2

    with pytest.raises(SystemExit) as exc:
        main(["-zf"])
    assert exc.value.code == 2
