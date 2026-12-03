import argparse
import json

import yaml

ENCODING = 'utf-8'
TRANSLATE_SIGNS = {"-": "- ", "+": "+ ", "=": "","*": ""}
PROG_USAGE = "usage: gendiff [-h] [-f FORMAT] first_file second_file"
PROG_DESCRIPTION = "Compares two configuration files and shows a difference."


def read_json_file(file_path):
    with open(file_path, 'r', encoding=ENCODING) as file:
        return json.load(file)
        #return json.dump(file.read())

def read_yaml_file(file_path):
    with open(file_path, 'r', encoding=ENCODING) as file:
        return yaml.safe_load(file)

def read_text_file(file_path):
    with open(file_path, 'r', encoding=ENCODING) as file:
        return json.loads(file.read())
    
def make_diff(file1, file2):  
    diff = {}
    all_keys = sorted(set(file1.keys()) | set(file2.keys()))
    for key in all_keys:
        if key not in file1:
            diff[key] = {"+": file2[key]}
        elif key not in file2:
            diff[key] = {"-": file1[key]}
        elif file1[key] != file2[key]:
            if isinstance(file1[key], dict) and isinstance(file2[key], dict):
                diff[key] = {"*": generate_diff(file1[key], file2[key])}          
            else:
                diff[key] = {"-": file1[key], "+": file2[key]}
        else:
            diff[key] = {"=": file1[key]}
    return diff


def stylish(value, replacer=' ', spaces_count=4):

    def add_replacer(level, ending = ''):
        return replacer * (spaces_count * level - len(ending)) + ending
    
    def output_value(value):
        if value is None:
            return 'null'
        elif isinstance(value, bool):
            return str(value).lower()
        else:
            return str(value)
    def unwrap_dict(value, level):
        result = ''
        for key, val in value.items():
            if isinstance(val, dict):
                result += f'{add_replacer(level)}{key}: {{\n{unwrap_dict(val, level + 1)}{add_replacer(level)}}}\n'
            else:
                result+=f'{add_replacer(level)}{key}: {output_value(val)}\n'
        return result
             
    def walk(node, level):
        result = ''
        for key, val in node.items():
            if isinstance(val, dict):
                for sign, elem in val.items():
                    if sign == '=' or sign == '+' or sign == '-':
                        if isinstance(elem, dict):
                            result+=f'{add_replacer(level, TRANSLATE_SIGNS[sign])}{key}: {{\n{unwrap_dict(elem, level + 1)}{add_replacer(level)}}}\n'
                        else:
                            result+=f'{add_replacer(level, TRANSLATE_SIGNS[sign])}{key}: {output_value(elem)}\n'
                    elif sign == '*':
                        result+=f'{add_replacer(level)}{key}: {{\n{walk(elem, level + 1)}{add_replacer(level)}}}\n'
                    else:
                        raise ValueError(f'Unknown sign: {sign}')
            else:
                result+=f'{add_replacer(level)}  {key}: {output_value(val)}\n'
        return result
    
    return f'{{\n{walk(value, 1)}}}'

def generate_diff(file1, file2, format="stylish"):
    if format == "stylish":
        return stylish(make_diff(file1, file2))
    else:
        raise ValueError(f'Unknown format: {format}')

def arg_parse():
    parser = argparse.ArgumentParser(
        prog = None,
        usage = PROG_USAGE,
        description=PROG_DESCRIPTION,
        epilog=None,
        add_help=True
    )
    parser.add_argument("first_file", help="First configuration file")
    parser.add_argument("second_file", help="Second configuration file")
    parser.add_argument(
        "-f", "--format",
        metavar="FORMAT",
        type=str,
        choices=["json", "yaml", "text"],
        help="set format of output" 
    )

    return parser.parse_args()

def run_program():

    args = arg_parse()

    if args.format == "json":
        read_stream = read_json_file
    elif args.format == "yaml":
        read_stream = read_yaml_file
    else:
        read_stream = read_text_file
    
    file1, file2 = read_stream(args.first_file), read_stream(args.second_file)

    print(stylish(generate_diff(file1, file2)))


def main():
    run_program()