# скрипт запуска программы
import sys

import yaml

from gendiff.cli import arg_parse
from gendiff.gendiff import generate_diff


def main():
    args = arg_parse()
    try:
        result = generate_diff(args.first_file, args.second_file, args.format)
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f'gendiff: {error}', file=sys.stderr)
        sys.exit(1)
    print(result)


if __name__ == "__main__":
    main()