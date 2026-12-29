# модуль работы c файлами

import json
from pathlib import Path

import yaml

ENCODING = 'utf-8'
JSON_EXT = '.json'
YAML_EXTS = ('.yml', '.yaml')


def read_file(file_path):
    return Path(file_path).resolve().read_text(encoding=ENCODING)


def get_format(file_path):
    file_path = str(file_path).lower()
    if file_path.endswith(JSON_EXT):
        return 'json'
    if file_path.endswith(YAML_EXTS):
        return 'yaml'
    raise ValueError(f'Unsupported file format: {file_path}')


def parse(content, data_format):
    if data_format == 'json':
        return json.loads(content)
    if data_format == 'yaml':
        return yaml.safe_load(content)
    raise ValueError(f'Unsupported data format: {data_format}')
