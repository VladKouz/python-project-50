from gendiff.formatter.json import to_json
from gendiff.formatter.plain import plain
from gendiff.formatter.stylish import stylish

FORMATTERS = {
    'stylish': stylish,
    'plain': plain,
    'json': to_json,
}


def get_formatter(format_name):
    if format_name not in FORMATTERS:
        raise ValueError(f'Unknown format: {format_name}')
    return FORMATTERS[format_name]
