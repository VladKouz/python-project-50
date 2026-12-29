# модуль основной логики - генерация различий, вывод различий по формату, 
# запуск программы

from gendiff.diff import diff_add, diff_gen_element
from gendiff.files import get_format, parse, read_file
from gendiff.formatter.formatter import get_formatter


def make_diff(file1, file2):
    diff = {}
    all_keys = sorted(set(file1.keys()) | set(file2.keys()))
    for key in all_keys:
        if key not in file1:
            diff_add(diff, 
                    diff_gen_element(key, 
                                    'added',
                                    new_value=file2[key]))
        elif key not in file2:
            diff_add(diff,
                    diff_gen_element(key,
                                    'removed', 
                                    old_value=file1[key]))
        elif isinstance(file1[key], dict) and isinstance(file2[key], dict):
            diff_add(diff, 
                    diff_gen_element(key, 
                                    'nested',
                                    children=make_diff(file1[key], 
                                    file2[key])))
        elif type(file1[key]) is type(file2[key]) and file1[key] == file2[key]:
            diff_add(diff, 
                    diff_gen_element(key,
                                    'unchanged',
                                    old_value=file1[key]))
        else:
            diff_add(diff,
                    diff_gen_element(key, 
                                    'updated',
                                    old_value=file1[key], 
                                    new_value=file2[key]))
    return diff


def generate_diff(file_path1, file_path2, format_name='stylish'):
    content1 = read_file(file_path1)
    content2 = read_file(file_path2)
    data_format1 = get_format(file_path1)
    data_format2 = get_format(file_path2)
    data1 = parse(content1, data_format1)
    data2 = parse(content2, data_format2)

    diff = make_diff(data1, data2)
    formatter = get_formatter(format_name)
    return formatter(diff)
