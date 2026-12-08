# а тут тесты

import sys
from pathlib import Path
import json
import yaml
import pytest

from gendiff.module_gendiff import (
    generate_diff,
    make_diff,
    read_file,
    run_program,
)

from gendiff.module_diff import diff_gen_element

ENCODING = 'utf-8'

def get_test_data_path(filename: str) -> Path:
    return Path(__file__).parent / 'test_data' / filename

def read_test_file(filename: str) -> str:
    path = get_test_data_path(filename)
    with path.open('r', encoding=ENCODING) as f:
        return f.read()


# --- Фикстуры данных ---

@pytest.fixture
def expected_simple_dict():
    return {'host': 'hexlet.io', 'timeout': 50, 'proxy': '123.234.53.22', 'follow': False}

@pytest.fixture
def small_json_file1():
    return read_file(get_test_data_path('small_json_1.json'))

@pytest.fixture
def small_json_file2():
    return read_file(get_test_data_path('small_json_2.json'))

@pytest.fixture
def small_yaml_file1():
    return read_file(get_test_data_path('small_yaml_1.yaml'))

@pytest.fixture
def small_yaml_file2():
    return read_file(get_test_data_path('small_yaml_2.yaml'))

@pytest.fixture
def expected_small():
    return {'added': {'key': 'added', 'status': 'added', 'old_value': None, 'new_value': [1, 2, 3], 'children': None}, 'common': {'key': 'common', 'status': 'nested', 'old_value': None, 'new_value': None, 'children': {'added_in_nested': {'key': 'added_in_nested', 'status': 'added', 'old_value': None, 'new_value': False, 'children': None}, 'setting1': {'key': 'setting1', 'status': 'unchanged', 'old_value': 'value1', 'new_value': None, 'children': None}, 'setting2': {'key': 'setting2', 'status': 'unchanged', 'old_value': 200, 'new_value': None, 'children': None}}}, 'null_value': {'key': 'null_value', 'status': 'updated', 'old_value': None, 'new_value': 'not null anymore', 'children': None}, 'removed': {'key': 'removed', 'status': 'removed', 'old_value': {'nested': True}, 'new_value': None, 'children': None}, 'unchanged': {'key': 'unchanged', 'status': 'unchanged', 'old_value': 'same', 'new_value': None, 'children': None}, 'updated': {'key': 'updated', 'status': 'updated', 'old_value': 42, 'new_value': 43, 'children': None}}


# --- Тесты чтения файлов ---

def test_read_json_file(expected_simple_dict):
    actual = read_file(get_test_data_path('simple_json.json'))
    assert actual == expected_simple_dict

def test_read_yaml_file(expected_simple_dict):
    actual = read_file(get_test_data_path('simple_yaml.yaml'))
    assert actual == expected_simple_dict

def test_read_file_missing():
    with pytest.raises(FileNotFoundError):
        read_file('no_such_file.json')

def test_read_file_invalid_json(tmp_path):
    bad = tmp_path / 'bad.json'
    bad.write_text('{не json', encoding=ENCODING)
    with pytest.raises(json.JSONDecodeError):
        read_file(str(bad))

def test_read_file_invalid_yaml(tmp_path):
    bad = tmp_path / 'bad.yaml'
    bad.write_text('key: [unclosed', encoding=ENCODING)
    with pytest.raises(yaml.YAMLError):
        read_file(str(bad))


# --- Тесты make_diff ---

def test_make_diff_json(small_json_file1, small_json_file2, expected_small):
    actual = make_diff(small_json_file1, small_json_file2)
    assert actual == expected_small

def test_make_diff_yaml(small_yaml_file1, small_yaml_file2, expected_small):
    actual = make_diff(small_yaml_file1, small_yaml_file2)
    assert actual == expected_small


# --- Тесты generate_diff (все форматы) ---

@pytest.mark.parametrize(
    'fmt, file1, file2, expected',
    [
        ('stylish', 'nested_json_1.json', 'nested_json_2.json', 'nested_stylish_out.txt'),
        ('stylish', 'nested_yaml_1.yaml', 'nested_yaml_2.yaml', 'nested_stylish_out.txt'),
        ('plain',   'nested_json_1.json', 'nested_json_2.json', 'nested_plain_out.txt'),
        ('plain',   'nested_yaml_1.yaml', 'nested_yaml_2.yaml', 'nested_plain_out.txt'),
        ('json',    'nested_json_1.json', 'nested_json_2.json', 'nested_json_out.txt'),
        ('json',    'nested_yaml_1.yaml', 'nested_yaml_2.yaml', 'nested_json_out.txt'),
    ],
    ids=[
        'json-stylish',
        'yaml-stylish',
        'json-plain',
        'yaml-plain',
        'json-json',
        'yaml-json',
    ],
)
def test_generate_diff_formats(fmt, file1, file2, expected):
    first = read_file(get_test_data_path(file1))
    second = read_file(get_test_data_path(file2))
    expected_text = read_test_file(expected)

    actual = generate_diff(first, second, fmt)
    assert actual == expected_text

def test_generate_diff_unknown_format(small_json_file1, small_json_file2):
    with pytest.raises(ValueError):
        generate_diff(small_json_file1, small_json_file2, 'unknown')

# --- Тесты CLI ---

@pytest.mark.parametrize('ext', ['json', 'yaml'], ids=['json', 'yaml'])
def test_cli_compares_files(ext, monkeypatch, capsys):
    file1 = str(get_test_data_path(f'nested_{ext}_1.{ext}'))
    file2 = str(get_test_data_path(f'nested_{ext}_2.{ext}'))
    monkeypatch.setattr(sys, 'argv', ['gendiff', '-f', 'stylish', file1, file2])

    run_program()

    expected = read_test_file('nested_stylish_out.txt')
    assert expected in capsys.readouterr().out