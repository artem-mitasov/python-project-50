import json

import yaml


def parse_data(content, file_format):
    formats = {
        '.json': json.loads,
        '.yaml': yaml.safe_load
    }
    return formats[file_format](content)