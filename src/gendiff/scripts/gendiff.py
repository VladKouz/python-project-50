# скрипт запуска программы

from gendiff.cli import arg_parse
from gendiff.gendiff import generate_diff


def main():
    args = arg_parse()
    print(generate_diff(args.first_file, args.second_file, args.format))


if __name__ == "__main__":
    main()