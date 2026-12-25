import json


def json_formatter(prepared_data):

    def iter_(prepared_data):
        result = {}
        for item in sorted(prepared_data, key=lambda x: x['key']):
            if item['type'] != 'nested':
                formatted_node = json_node_formatter(item)
                if formatted_node:
                    result.update(formatted_node)
            else:
                result.update(
                    {
                        item['key']: iter_(item["children"])
                    }
                    )
        return result
    return json.dumps(iter_(prepared_data), indent=4)


def json_node_formatter(knot):
    match knot['type']:
        case 'removed':
            return {
                knot['key']: {
                    'status': knot['type'], 
                    'value': sort_dict(knot['removed_value'])
                    }
                }
        case 'added':
            return {
                knot['key']: {
                    'status': knot['type'], 
                    'value': sort_dict(knot['added_value'])
                    }
                }
        case 'changed':
            return {
                knot['key']: {
                    'status': knot['type'], 
                    'old_value': sort_dict(knot['removed_value']), 
                    'new_value': sort_dict(knot['added_value'])
                    }
                    }


def sort_dict(value):
    if isinstance(value, dict):
        return {
            key: sort_dict(val)
            for key, val in sorted(value.items())
        }
    if isinstance(value, list):
        return [sort_dict(item) for item in value]
    return value