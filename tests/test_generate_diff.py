# а тут тесты

import json
import sys
from pathlib import Path

import pytest
import yaml

from gendiff.gendiff import generate_diff
from gendiff.scripts.gendiff import main

ENCODING = 'utf-8'


def get_test_data_path(filename: str) -> Path:
    return Path(__file__).parent / 'test_data' / filename


def read_test_file(filename: str) -> str:
    path = get_test_data_path(filename)
    with path.open('r', encoding=ENCODING) as f:
        return f.read()


# --- Тесты generate_diff (все форматы) ---
@pytest.mark.parametrize(
    'fmt, file1, file2, expected',
    [
        ('stylish', 'nested_json_1.json', 'nested_json_2.json',
         'nested_stylish_out.txt'),
        ('stylish', 'nested_yaml_1.yaml', 'nested_yaml_2.yaml',
         'nested_stylish_out.txt'),
        ('plain', 'nested_json_1.json', 'nested_json_2.json',
         'nested_plain_out.txt'),
        ('plain', 'nested_yaml_1.yaml', 'nested_yaml_2.yaml',
         'nested_plain_out.txt'),
        ('json', 'nested_json_1.json', 'nested_json_2.json',
         'nested_json_out.txt'),
        ('json', 'nested_yaml_1.yaml', 'nested_yaml_2.yaml',
         'nested_json_out.txt'),
        ('stylish', 'simple_json_1.json', 'simple_json_2.json',
         'simple_stylish_out.txt'),
        ('stylish', 'simple_yaml_1.yaml', 'simple_yaml_2.yaml',
         'simple_stylish_out.txt'),
        ('plain', 'simple_json_1.json', 'simple_json_2.json',
         'simple_plain_out.txt'),
        ('plain', 'simple_yaml_1.yaml', 'simple_yaml_2.yaml',
         'simple_plain_out.txt'),
        ('json', 'simple_json_1.json', 'simple_json_2.json',
         'simple_json_out.txt'),
        ('json', 'simple_yaml_1.yaml', 'simple_yaml_2.yaml',
         'simple_json_out.txt'),


    ],
    ids=[
        'nested-json-stylish',
        'nested-yaml-stylish',
        'nested-json-plain',
        'nested-yaml-plain',
        'nested-json-json',
        'nested-yaml-json',
        'simple-stylish-json',
        'simple-stylish-yaml',
        'simple-plain-json',
        'simple-plain-yaml',
        'simple-json-json',
        'simple-json-yaml',

    ],
)
def test_generate_diff_formats(fmt, file1, file2, expected):
    first = get_test_data_path(file1)
    second = get_test_data_path(file2)
    expected_text = read_test_file(expected)

    actual = generate_diff(first, second, fmt)
    assert actual == expected_text


# --- Тесты generate_diff сценарий negative ---
def test_generate_diff_missing_file():
    with pytest.raises(FileNotFoundError):
        generate_diff('no_such_file.json', 'no_such_file_2.json', 'stylish')


def test_generate_diff_unknown_format():
    with pytest.raises(ValueError, match='Unknown format'):
        first = get_test_data_path('simple_json_1.json')
        second = get_test_data_path('simple_json_2.json')
        generate_diff(first, second, 'unknown')


def test_generate_diff_invalid_json_format(tmp_path):
    bad = tmp_path / 'bad.json'
    bad.write_text('{не json', encoding=ENCODING)
    with pytest.raises(json.JSONDecodeError):
        generate_diff(bad, get_test_data_path('simple_json_2.json'))


def test_generate_diff_invalid_yaml_format(tmp_path):
    bad = tmp_path / 'bad.yaml'
    bad.write_text('key: [unclosed', encoding=ENCODING)
    with pytest.raises(yaml.YAMLError):
        generate_diff(bad, get_test_data_path('simple_yaml_2.yaml'))


def test_invalid_extension():
    with pytest.raises(ValueError, match='Unsupported file format'):
        first = get_test_data_path('simple_json_out.txt')
        second = get_test_data_path('simple_plain_out.txt')
        generate_diff(first, second)


# --- Тесты CLI ---
@pytest.mark.parametrize('ext', ['json', 'yaml'], ids=['json', 'yaml'])
def test_cli_compares_files(ext, monkeypatch, capsys):
    file1 = str(get_test_data_path(f'nested_{ext}_1.{ext}'))
    file2 = str(get_test_data_path(f'nested_{ext}_2.{ext}'))
    monkeypatch.setattr(sys, 'argv', ['gendiff', '-f', 'stylish', file1, file2])

    main()

    expected = read_test_file('nested_stylish_out.txt')
    assert expected in capsys.readouterr().out


def test_cli_missing_file(tmp_path, monkeypatch, capsys):
    first = tmp_path / 'missing.json'
    second = get_test_data_path('simple_json_2.json')
    monkeypatch.setattr(sys, 'argv', ['gendiff', str(first), str(second)])

    with pytest.raises(SystemExit) as exc:
        main()

    captured = capsys.readouterr()
    assert exc.value.code == 1
    assert captured.out == ''
    assert 'missing.json' in captured.err
    assert 'Traceback' not in captured.err


def test_cli_unknown_format(monkeypatch, capsys):
    first = get_test_data_path('simple_json_1.json')
    second = get_test_data_path('simple_json_2.json')
    monkeypatch.setattr(
        sys, 'argv', ['gendiff', '-f', 'unknown', str(first), str(second)]
    )

    with pytest.raises(SystemExit) as exc:
        main()

    captured = capsys.readouterr()
    assert exc.value.code == 1
    assert captured.out == ''
    assert 'Unknown format: unknown' in captured.err
    assert 'Traceback' not in captured.err


@pytest.mark.parametrize(
    ('name', 'content'),
    [('invalid.json', '{invalid'), ('invalid.yaml', 'key: [unclosed')],
)
def test_cli_invalid_file(name, content, tmp_path, monkeypatch, capsys):
    first = tmp_path / name
    first.write_text(content, encoding=ENCODING)
    second = get_test_data_path('simple_json_2.json')
    monkeypatch.setattr(sys, 'argv', ['gendiff', str(first), str(second)])

    with pytest.raises(SystemExit) as exc:
        main()

    captured = capsys.readouterr()
    assert exc.value.code == 1
    assert captured.out == ''
    assert 'gendiff:' in captured.err
    assert 'Traceback' not in captured.err