from gendiff.formatters.json_formatter import json_formatter
from gendiff.formatters.plain_formatter import plain_formatter
from gendiff.formatters.stylish_formatter import stylish_formatter

formatters = {
    'stylish': stylish_formatter,
    'plain': plain_formatter,
    'json': json_formatter
}