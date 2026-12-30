import argparse
import sys

from gendiff.formatters import available_formatters
from gendiff.generate_diff import generate_diff


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Compares two configuration files (JSON and YAML) "
            "and shows a difference."
        )
    )
    parser.add_argument(
        '-f', 
        '--format',
        default='stylish', 
        help=(
            f"set format of output. "
            f"Available formats: {available_formatters()}. "
            f"Default: %(default)s"
        )
        )
    parser.add_argument("first_file")
    parser.add_argument("second_file")

    argument = parser.parse_args()
    try:
        print(
            generate_diff(
                argument.first_file,
                argument.second_file,
                argument.format
                )
            )
    except ValueError as e:
        print(e, file=sys.stderr) 
        sys.exit(1)


if __name__ == "__main__":
    main()