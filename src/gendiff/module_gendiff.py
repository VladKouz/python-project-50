import argparse
import json

import yaml

from formatter.module_formatter import stylish
from gendiff.module_diff import diff_add, diff_gen_element

ENCODING = 'utf-8'

PROG_USAGE = "usage: gendiff [-h] [-f FORMAT] first_file second_file"
PROG_DESCRIPTION = "Compares two configuration files and shows a difference."


def read_json_file(file_path):
    with open(file_path, 'r', encoding=ENCODING) as file:
        return json.load(file)
        #return json.dump(file.read())

def read_yaml_file(file_path):
    with open(file_path, 'r', encoding=ENCODING) as file:
        return yaml.safe_load(file)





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




def generate_diff(file1, file2, format="stylish"):
    if format == "stylish":
        return stylish(make_diff(file1, file2))
    else:
        raise ValueError(f'Unknown format: {format}')

def arg_parse():
    parser = argparse.ArgumentParser(
        usage = PROG_USAGE,
        description=PROG_DESCRIPTION,
        add_help=True
    )
    parser.add_argument("first_file", help="First configuration file")
    parser.add_argument("second_file", help="Second configuration file")
    parser.add_argument("-f", "--format", metavar="FORMAT", type=str, choices=["json", "yaml"], help="set format of output")

    return parser.parse_args()




def run_program():

    args = arg_parse()

    if args.format == "json":
        read_stream = read_json_file
    elif args.format == "yaml":
        read_stream = read_yaml_file

    file1, file2 = read_stream(args.first_file), read_stream(args.second_file)
    print(generate_diff(file1, file2),'stylish')
