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
'''
diff = {dif_marker+str(key): {'key': str,
        'diff_marker': str, # + - = * 
        'value' = any,
        'children' = dict},
        }
'''
def diff_gen_element(key, diff_marker, element):
    if isinstance(element, dict) and diff_marker == "*":
        value, children = None, element
    else:
        value, children = element, None
    return {diff_marker+str(key): {'key': key, 'marker': diff_marker, 'value': value, 'children': children}}

def diff_add(diff, diff_element):
    diff.update(diff_element)

def diff_have_children(diff_element):
    return diff_element[1]['children'] is not None

def diff_get_key(diff_element):
    return diff_element[1]['key']

def diff_get_marker(diff_element):
    return diff_element[1]['marker']

def diff_get_value(diff_element):
    return diff_element[1]['value']

def diff_get_children(diff_element):
    return diff_element[1]['children']


def make_diff(file1, file2):  
    diff = {}
    all_keys = sorted(set(file1.keys()) | set(file2.keys()))
    #print('allkeys >>>>>>>',all_keys)
    for key in all_keys:
        if key not in file1:
            diff_add(diff, diff_gen_element(key, "+", file2[key]))
        elif key not in file2:
            diff_add(diff, diff_gen_element(key, "-", file1[key]))
        elif file1[key] != file2[key]:
            if isinstance(file1[key], dict) and isinstance(file2[key], dict):
                diff_add(diff, diff_gen_element(key, "*", make_diff(file1[key], file2[key])))       
            else:
                diff_add(diff, diff_gen_element(key, "-", file1[key]))
                diff_add(diff, diff_gen_element(key, "+", file2[key]))
        else:
            diff_add(diff, diff_gen_element(key, "=", file1[key]))
       #print(key , diff)
    return diff


def stylish(value, replacer=' ', spaces_count=4):

    def add_replacer(level, ending = ''):
        return replacer * (spaces_count * level - len(ending)) + ending
    
    def normalize_value(value):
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
                result+=f'{add_replacer(level)}{key}: {normalize_value(val)}\n'
        return result
             
    def walk(node, level):
        result = ''
        for item in node.items():
            #print(f'key {diff_get_key(item)} item: {item}')            
            marker =  diff_get_marker(item) 
            if diff_have_children(item):             
                result+=f'{add_replacer(level, TRANSLATE_SIGNS[marker])}{diff_get_key(item)}: {{\n{walk(diff_get_children(item), level + 1)}{add_replacer(level)}}}\n'
            else:
                if isinstance(diff_get_value(item), dict):
                    result+=f'{add_replacer(level,TRANSLATE_SIGNS[marker])}{diff_get_key(item)}: {{\n{unwrap_dict(diff_get_value(item), level + 1)}{add_replacer(level)}}}\n'
                else:
                    result+=f'{add_replacer(level,TRANSLATE_SIGNS[marker])}{diff_get_key(item)}: {normalize_value(diff_get_value(item))}\n'
                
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
    print(generate_diff(file1, file2),'stylish')

def main():
    run_program()