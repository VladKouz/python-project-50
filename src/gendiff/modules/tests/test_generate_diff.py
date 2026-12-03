import sys

from gendiff import generate_diff, read_json_file, read_yaml_file, run_program, stylish

SIMPLE_JSON_FILE_PATH = 'src/gendiff/modules/tests/test_data/simple_file.json'
SIMPLE_YAML_FILE_PATH = 'src/gendiff/modules/tests/test_data/simple_file.yaml'
FILE_3_JSON_FILE_PATH = 'src/gendiff/modules/tests/test_data/file3.json'
FILE_4_JSON_FILE_PATH = 'src/gendiff/modules/tests/test_data/file4.json'
FILE_3_YAML_FILE_PATH = 'src/gendiff/modules/tests/test_data/file3.yaml'
FILE_4_YAML_FILE_PATH = 'src/gendiff/modules/tests/test_data/file4.yaml'
DIFF_3_4_FILE_PATH = 'src/gendiff/modules/tests/test_data/diff_3_4.txt'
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
    expected = {'key1': {'=': 'value1'}, 'key2': {'-': 'value2', '+': 'value3'}, 'key3': {'+': 'value4'}}
    actual = generate_diff(file1, file2)
    assert isinstance(actual, dict)
    assert expected == actual

    file1 = {"key2": "value1", "key1": "value2"}
    file2 = {"key2": "value1", "key1": "value3"}
    expected = {'key1': {'-': 'value2', '+': 'value3'}, 'key2': {'=': 'value1'}}
    actual = generate_diff(file1, file2)
    assert isinstance(actual, dict)
    assert expected == actual

def test_run_program_json():
    with open(DIFF_3_4_FILE_PATH, 'r', encoding=ENCODING) as file:
        expected = file.read()
    actual = stylish(generate_diff(read_json_file(FILE_3_JSON_FILE_PATH), read_json_file(FILE_4_JSON_FILE_PATH)))
    assert isinstance(actual, str)
    assert expected == actual

def test_run_program_yaml():
    with open(DIFF_3_4_FILE_PATH, 'r', encoding=ENCODING) as file:
        expected = file.read()
    actual = stylish(generate_diff(read_yaml_file(FILE_3_YAML_FILE_PATH), read_yaml_file(FILE_4_YAML_FILE_PATH)))
    assert isinstance(actual, str)
    assert expected == actual

def test_cli_compares_json_files(tmp_path, monkeypatch, capsys):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text('{"host": "old"}', encoding="utf-8")
    second.write_text('{"host": "new"}', encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["gendiff", "-f", "json", str(first), str(second)])

    run_program()

    expected = "{\n  - host: old\n  + host: new\n}"
    assert expected in capsys.readouterr().out
