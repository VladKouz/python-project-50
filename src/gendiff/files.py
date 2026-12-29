# модуль работы c файлами

import json
import os

import yaml

ENCODING = 'utf-8'
JSON_EXT = '.json'
YAML_EXTS = ('.yml', '.yaml')


def read_file(file_path):
    file_path = os.path.abspath(file_path)
    if str(file_path).endswith(JSON_EXT):
        return read_json_file(file_path)
    elif str(file_path).endswith(YAML_EXTS):
        return read_yaml_file(file_path)
    else:
        raise ValueError(f'Unsupported file format: {file_path}')


def read_json_file(file_path):
    with open(file_path, encoding=ENCODING) as file:
        return json.load(file)


def read_yaml_file(file_path):
    with open(file_path, encoding=ENCODING) as file:
        return yaml.safe_load(file)
