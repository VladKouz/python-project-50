import sys
from pathlib import Path

import pytest

from gendiff.module_gendiff import (
    generate_diff,
    make_diff,
    read_json_file,
    read_yaml_file,
    run_program,
    stylish,
)

ENCODING = 'utf-8'

@pytest.fixture
def file1():
    return {"key1": "value1", "key2": "value2"}

@pytest.fixture
def file2():
    return {"key1": "value1", "key2": "value3", "key3": "value4"}

def get_test_data_path(filename):
    return Path(__file__).parent / "test_data" / filename

def read_file(filename):
    with open(get_test_data_path(filename), 'r', encoding=ENCODING) as file:
        return file.read()


def test_read_json_file():
    expected = read_file('resolved_simple.txt')
    actual = read_json_file(get_test_data_path('simple_file.json'))
    assert isinstance(actual, dict)
    assert str(actual) == expected

def test_read_yaml_file():
    expected = read_file('resolved_simple.txt')
    actual = read_yaml_file(get_test_data_path('simple_file.yaml'))
    assert isinstance(actual, dict)
    assert str(actual) == expected

def test_make_diff(file1, file2):
    expected = {'=key1': {'key': 'key1', 'marker': '=', 'value': 'value1', 'children': None}, '-key2': {'key': 'key2', 'marker': '-', 'value': 'value2', 'children': None}, '+key2': {'key': 'key2', 'marker': '+', 'value': 'value3', 'children': None}, '+key3': {'key': 'key3', 'marker': '+', 'value': 'value4', 'children': None}}
    actual = make_diff(file1, file2)
    assert isinstance(actual, dict)
    assert actual == expected


def test_generate_diff(file1, file2):
    expected = '{\n    key1: value1\n  - key2: value2\n  + key2: value3\n  + key3: value4\n}'
    actual = generate_diff(file1, file2,"stylish")
    assert isinstance(actual, str)
    assert expected == actual


def test_run_program_json():
    expected = read_file('diff_3_4.txt')
    actual = stylish(make_diff(read_json_file(get_test_data_path('file3.json')), read_json_file(get_test_data_path('file4.json'))))
    assert isinstance(actual, str)
    assert expected == actual

def test_run_program_yaml():
    expected = read_file('diff_3_4.txt')
    actual = generate_diff(read_yaml_file(get_test_data_path('file3.yaml')), read_yaml_file(get_test_data_path('file4.yaml')), "stylish")
    assert isinstance(actual, str)
    assert expected == actual

def test_cli_compares_json_files(monkeypatch, capsys):
    first = get_test_data_path('file3.json')
    second = get_test_data_path('file4.json')
    monkeypatch.setattr(sys, "argv", ["gendiff", "-f", "json", str(first), str(second)])

    run_program()

    expected = read_file('diff_3_4.txt')
    assert expected in capsys.readouterr().out
