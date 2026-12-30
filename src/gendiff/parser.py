import json

import yaml


def parse_data(content, file_format):
    formats = {
        '.json': json.loads,
        '.yaml': yaml.safe_load
    }
    try:
        return formats[file_format](content)
    except KeyError:
        raise ValueError(
            f"Unsupported file format: '{file_format}'. "
            f"Supported formats: {', '.join(formats.keys())}"
        )
