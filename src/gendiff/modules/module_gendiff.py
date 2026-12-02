import argparse


def intro():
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
    print(args)
    #
    #if "--help" in sys.argv or "-h" in sys.argv:
    #   print(args)
    #   parser.print_help()