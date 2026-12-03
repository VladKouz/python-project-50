import sys

from gendiff.scripts.gendiff import main


def test_cli_compares_json_files(tmp_path, monkeypatch, capsys):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text('{"host": "old"}', encoding="utf-8")
    second.write_text('{"host": "new"}', encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["gendiff", str(first), str(second)])

    main()

    assert "- host: old\n+ host: new" in capsys.readouterr().out
