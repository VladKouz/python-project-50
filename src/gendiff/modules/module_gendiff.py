import argparse

from gendiff import generate_diff
from gendiff.modules.file_reading import read_json_file

#from gendiff.modules.generate_diff import gen_diff as generate_diff


def start():
    '''
    class argparse.ArgumentParser(prog=None, usage=None, description=None, epilog=None, parents=[], formatter_class=argparse.HelpFormatter, prefix_chars='-', fromfile_prefix_chars=None, argument_default=None, conflict_handler='error', add_help=True, allow_abbrev=True, exit_on_error=True, *, suggest_on_error=True, color=True)
    '''
    parser = argparse.ArgumentParser(
        prog = None,
        usage = "usage: gendiff [-h] [-f FORMAT] first_file second_file",
        description="Compares two configuration files and shows a difference.",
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

    return args

def run_program():

    args = start()
    print(args)

    file1 = read_json_file(args.first_file)
    file2 = read_json_file(args.second_file)

    #####
    print(file1)
    print(file2)

    diff = generate_diff(file1, file2)

    #####
    print(diff)
    #
    #if "--help" in sys.argv or "-h" in sys.argv:
    #   print(args)
    #   parser.print_help()


def main():
    run_program()