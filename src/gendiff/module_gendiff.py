# модуль основной логики - генерация различий, вывод различий по формату, запуск программы

from formatter.module_formatter import plain, stylish, to_json
from gendiff.module_cli import arg_parse
from gendiff.module_diff import diff_add, diff_gen_element
from gendiff.module_files import read_file


def make_diff(file1, file2):
    diff = {}
    all_keys = sorted(set(file1.keys()) | set(file2.keys()))
    for key in all_keys:
        if key not in file1:
            diff_add(diff, diff_gen_element(key, 'added', new_value=file2[key]))
        elif key not in file2:
            diff_add(diff, diff_gen_element(key, 'removed', old_value=file1[key]))
        elif type(file1[key]) is type(file2[key]) and file1[key] == file2[key]:
            diff_add(diff, diff_gen_element(key, 'unchanged', old_value=file1[key]))
        elif isinstance(file1[key], dict) and isinstance(file2[key], dict):
            diff_add(diff, diff_gen_element(key, 'nested',
                                            children=make_diff(file1[key], file2[key])))
        else:
            diff_add(diff, diff_gen_element(key, 'updated',
                                            old_value=file1[key], new_value=file2[key]))
    return diff


def generate_diff(file1, file2, format='stylish'):
    if format == 'stylish':
        return stylish(make_diff(file1, file2))
    elif format == 'plain':
        return plain(make_diff(file1, file2))
    elif format == 'json':
        return to_json(make_diff(file1, file2))
    else:
        raise ValueError(f'Unknown format: {format}')



def run_program():
    args = arg_parse()
    file1, file2 = read_file(args.first_file), read_file(args.second_file)
    print(make_diff(file1, file2))
    print(generate_diff(file1, file2, args.format))
