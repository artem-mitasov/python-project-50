def stylish(prepared_to_format):
    results = []
    for knot in prepared_to_format:
        if knot['type'] == 'removed':
            result = (
                f"  - {knot['key']}: "
                f"{format_bool_value(knot['removed_value'])}"
            )
        elif knot['type'] == 'added':
            result = (
                f"  + {knot['key']}: "
                f"{format_bool_value(knot['added_value'])}"
            )
        elif knot['type'] == 'changed':
            result = (
                f"  - {knot['key']}: {format_bool_value(knot['removed_value'])}"
                f"\n"
                f"  + {knot['key']}: {format_bool_value(knot['added_value'])}"
            )
        else:
            result = f"    {knot['key']}: {format_bool_value(knot['value'])}"

        results.append(result)

    return '{\n}' if results == [] else f"{{\n{('\n').join(results)}\n}}"


def format_bool_value(value):
    if isinstance(value, bool):
        return str(value).lower()
    else:
        return value


formatters = {
    'stylish': stylish
}
