import argparse
import json

ENCODING = 'utf-8'
TRANSLATE_SIGNS = {"-": "- ", "+": "+ ", "=": "  "}
PROG_USAGE = "usage: gendiff [-h] [-f FORMAT] first_file second_file"
PROG_DESCRIPTION = "Compares two configuration files and shows a difference."


def read_json_file(file_path):
    with open(file_path, 'r', encoding=ENCODING) as file:
        return json.load(file)
        #return json.dump(file.read())
    
def generate_diff(file1, file2):  
    diff = {}
    all_keys = sorted(set(file1.keys()) | set(file2.keys()))
    for key in all_keys:
        if key not in file1:
            diff[key] = {"+": file2[key]}
        elif key not in file2:
            diff[key] = {"-": file1[key]}
        elif file1[key] != file2[key]:
            diff[key] = {"-": file1[key], "+": file2[key]}
        else:
            diff[key] = {"=": file1[key]}
    
    result = [] 
    for key, changes in diff.items():
        for sign, value in changes.items():
            result.append(f"{TRANSLATE_SIGNS[sign]}{key}: {value}")
    return "\n".join(result)

def run_program():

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
        metavar="FORMAT",          # именно это слово будет в справке: FORMAT
        type=str,
        choices=["json", "csv", "text"],  # можно убрать choices, если не нужны ограничения
        help="set format of output"
)

    args = parser.parse_args()
  
    file1 = read_json_file(args.first_file)
    file2 = read_json_file(args.second_file)

    #####
    print(file1)
    print(file2)

    diff = generate_diff(file1, file2)

    #####
    print(diff)

def main():
    run_program()