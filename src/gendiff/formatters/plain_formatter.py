def plain_formatter(prepared_data):
    current_path = []

    def iter_(prepared_data, current_path):
        result = []
        for item in prepared_data:
            if item['type'] != 'nested':
                result.append(
                    plain_node_formatter(item, current_path)
                    )
            else:
                result.append(
                    iter_(item["children"], current_path + [item['key']])
                    )
        result = list(filter(lambda x: x not in (None, ''), result))
        return ("\n").join(result)
    return iter_(prepared_data, current_path)


def plain_node_formatter(node, current_path):
    path = property_path(current_path, node['key'])
    match node['type']:
        case 'removed':
            return f"Property '{path}' was removed"
        case 'added':
            return (
                f"Property '{path}' was added with value: "
                f"{plain_format_value(node['added_value'])}"
            )
        case 'changed':
            return (
                f"Property '{path}' was updated. "
                f"From {plain_format_value(node['removed_value'])} "
                f"to {plain_format_value(node['added_value'])}"
            )


def plain_format_value(value):
    if isinstance(value, str):
        return f"'{value}'"
    elif isinstance(value, bool):
        return str(value).lower()
    elif value is None:
        return 'null'
    elif isinstance(value, (list, dict)):
        return '[complex value]'
    else:
        return str(value)


def property_path(current_path, value):
    return ".".join(current_path + [value])