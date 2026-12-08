# модуль работы с аргументами запуска командной строки

import argparse

PROG_USAGE = 'usage: gendiff [-h] [-f FORMAT] first_file second_file'
PROG_DESCRIPTION = 'Compares two configuration files and shows a difference.'
FIRST_FILE_HELP = ['first_file','First configuration file'] 
SECOND_FILE_HELP = ['second_file','Second configuration file']
CHOICES = ['stylish', 'plain', 'json']
FORMAT_HELP = ['-f', '--format', 'set format of output']

def arg_parse():
    parser = argparse.ArgumentParser(
        usage = PROG_USAGE,
        description=PROG_DESCRIPTION,
        add_help=True
    )
    parser.add_argument(FIRST_FILE_HELP[0], help=FIRST_FILE_HELP[1])
    parser.add_argument(SECOND_FILE_HELP[0], help=SECOND_FILE_HELP[1])
    parser.add_argument(FORMAT_HELP[0], FORMAT_HELP[1], metavar='FORMAT', type=str, choices=CHOICES, help=FORMAT_HELP[2])

    return parser.parse_args()