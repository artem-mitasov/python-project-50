import argparse
from pathlib import Path

from gendiff.formatters import formatters
from gendiff.scripts.build_diff import build_diff
from gendiff.scripts.parser import parse_data


def main():
    available_formats = ', '.join(formatters.keys())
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
            f"set format of output. Available formats: {available_formats}. "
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
        print(e) 


def generate_diff(filepath1, filepath2, format_name='stylish'):

    file1 = parse_data(*extract_content_format(filepath1))
    file2 = parse_data(*extract_content_format(filepath2))

    prepared_data = build_diff(file1, file2)

    if format_name not in formatters:
        available_formats = ', '.join(formatters.keys())
        raise ValueError(
            f"Unknown format: '{format_name}'. "
            f"Available formats: {available_formats}"
        )

    selected_formatter = formatters[format_name]
    return selected_formatter(prepared_data)


def extract_content_format(filepath):
    content = open(filepath).read()
    file_format = Path(filepath).suffix
    if file_format == '.yml':
        file_format = '.yaml'
    return content, file_format


if __name__ == "__main__":
    main()