from gendiff.formatters.json_formatter import json_formatter
from gendiff.formatters.plain_formatter import plain_formatter
from gendiff.formatters.stylish_formatter import stylish_formatter

_formatters = {
    'stylish': stylish_formatter,
    'plain': plain_formatter,
    'json': json_formatter
}


def select_formatter(prepared_data, format_name='stylish'):
    if format_name not in _formatters:
        raise ValueError(
            f"Unknown format: '{format_name}'. "
            f"Available formats: {available_formatters()}"
        )

    return _formatters[format_name](prepared_data)


def available_formatters():
    return ', '.join(_formatters.keys())