def stylish_formatter(prepared_data):
    depth = ""
    step = "    "

    def iter_(prepared_data, depth, step):
        result = []
        for item in prepared_data:
            if item['type'] != 'nested':
                result.append(
                    f'{stylish_node_formatter(item, depth, step)}'
                    )
            else:
                result.append(
                    f'{depth + step}{item["key"]}: '
                    f'{iter_(item["children"], depth + step, step)}'
                    )
        return (
            f'{depth}{{\n}}' if result == [] else 
            f"{{\n{('\n').join(result)}\n{depth}}}"
        ) 
    return iter_(prepared_data, depth, step)


def stylish_node_formatter(knot, depth, step):
    match knot['type']:
        case 'removed':
            value = output_formatter(knot['removed_value'], depth, step)
            return (
                f"{depth}  - {knot['key']}: "
                f"{value}"
            )

        case 'added':
            value = output_formatter(knot['added_value'], depth, step)
            return (
                f"{depth}  + {knot['key']}: "
                f"{value}"
            )

        case 'changed':
            removed = output_formatter(knot['removed_value'], depth, step)
            added = output_formatter(knot['added_value'], depth, step)
            return (
                f"{depth}  - {knot['key']}: {removed}\n"
                f"{depth}  + {knot['key']}: {added}"
            )

        case 'unchanged':
            value = output_formatter(knot['value'], depth, step)
            return f"{depth}    {knot['key']}: {value}"


def inner_dict_formatter(any_dict, depth, step):
    res = ['{']
    for key, value in sorted(any_dict.items()):
        if not isinstance(value, dict):
            res.append(f"{depth + step}{key}: {format_value(value)}")
        else:
            res.append(
                f"{depth + step}{key}: "
                f"{inner_dict_formatter(value, depth + step, step)}"
                ) 
    return (
        f'{("\n").join(res)}'
        f'\n{depth}}}'
        )


def format_value(value):
    if isinstance(value, bool):
        return str(value).lower()
    elif value is None:
        return 'null'
    else:
        return value


def output_formatter(value, depth, step):
    if isinstance(value, dict):
        return inner_dict_formatter(value, depth + step, step)
    else:
        return format_value(value)
