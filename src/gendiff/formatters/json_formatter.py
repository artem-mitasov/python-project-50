import json


def json_formatter(prepared_data):
    return json.dumps(prepared_data, indent=4)