# модуль работы c аргументами запуска командной строки

import argparse


def arg_parse():
    parser = argparse.ArgumentParser(
        usage='usage: gendiff [-h] [-f FORMAT] first_file second_file',
        description='Compares two configuration files and shows a difference.',
        add_help=True
    )
    parser.add_argument('first_file', help='First configuration file')
    parser.add_argument('second_file', help='Second configuration file')
    parser.add_argument('-f',
                        '--format', 
                        metavar='FORMAT', 
                        type=str, 
                        default='stylish', 
                        help='set format of output')

    return parser.parse_args()