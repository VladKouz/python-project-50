import sys
import argparse

def main():
    '''
    class argparse.ArgumentParser(prog=None, usage=None, description=None, epilog=None, parents=[], formatter_class=argparse.HelpFormatter, prefix_chars='-', fromfile_prefix_chars=None, argument_default=None, conflict_handler='error', add_help=True, allow_abbrev=True, exit_on_error=True, *, suggest_on_error=True, color=True)
    '''
    parser = argparse.ArgumentParser(description="Compares two configuration files and shows a difference.")
    parser.usage = "usage: gendiff [-h] first_file second_file"
    parser.add_argument("first_file", help="First configuration file")
    parser.add_argument("second_file", help="Second configuration file")

    args = parser.parse_args()
    print(args)
    #
    #if "--help" in sys.argv or "-h" in sys.argv:
    #   print(args)
    #   parser.print_help()
       

if __name__ == "__main__":
    main()