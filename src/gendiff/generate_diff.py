from pathlib import Path

from gendiff.build_diff import build_diff
from gendiff.formatters import select_formatter
from gendiff.parser import parse_data


def generate_diff(filepath1, filepath2, format_name='stylish'):
    data1 = parse_data(*extract_content_format(filepath1))
    data2 = parse_data(*extract_content_format(filepath2))
    prepared_data = build_diff(data1, data2)
    return select_formatter(prepared_data, format_name)


def extract_content_format(filepath):
    content = Path(filepath).read_text(encoding="utf-8")
    file_format = Path(filepath).suffix
    if file_format == '.yml':
        file_format = '.yaml'
    return content, file_format
