import sys

from gendiff import generate_diff, read_json_file, read_yaml_file, run_program

SIMPLE_JSON_FILE_PATH = 'src/gendiff/modules/tests/test_data/simple_file.json'
SIMPLE_YAML_FILE_PATH = 'src/gendiff/modules/tests/test_data/simple_file.yaml'
RESOLVED_SIMPLE_FILE_PATH = 'src/gendiff/modules/tests/test_data/resolved_simple.txt'
RESOLVED_SIMPLE = {'host': 'hexlet.io', 'timeout': 50, 'proxy': '123.234.53.22', 'follow': False}
ENCODING = 'utf-8'

def test_read_json_file():
    #with open(RESOLVED_SIMPLE_FILE_PATH, 'r', encoding=ENCODING) as file:
    #    expected = "\n".join(file.readlines())
    expected = RESOLVED_SIMPLE
    actual = read_json_file(SIMPLE_JSON_FILE_PATH)
    assert isinstance(actual, dict)
    assert actual == expected

def test_read_yaml_file():
    expected = RESOLVED_SIMPLE
    actual = read_yaml_file(SIMPLE_YAML_FILE_PATH)
    assert isinstance(actual, dict)
    assert actual == expected

def test_generate_diff():
    # test simple diff
    file1 = {"key1": "value1", "key2": "value2"}
    file2 = {"key1": "value1", "key2": "value3", "key3": "value4"}
    diff = generate_diff(file1, file2)
    assert isinstance(diff, str)
    assert "  key1: value1\n- key2: value2\n+ key2: value3\n+ key3: value4" == diff

    file1 = {"key2": "value1", "key1": "value2"}
    file2 = {"key2": "value1", "key1": "value3"}
    diff = generate_diff(file1, file2)
    assert isinstance(diff, str)
    assert "- key1: value2\n+ key1: value3\n  key2: value1" == diff

def test_cli_compares_json_files(tmp_path, monkeypatch, capsys):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text('{"host": "old"}', encoding="utf-8")
    second.write_text('{"host": "new"}', encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["gendiff", str(first), str(second)])

    run_program()

    assert "- host: old\n+ host: new" in capsys.readouterr().out
