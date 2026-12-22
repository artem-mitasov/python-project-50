def build_diff(file1, file2):
    prepared_data = []
    keys = set(file1) | set(file2)
    
    for key in sorted(keys):
        knot = {}
        knot['key'] = key

        if key in file1 and (key not in file2):
            knot['type'] = 'removed'
            knot['removed_value'] = file1[key]

        elif key in file2 and (key not in file1):
            knot['type'] = 'added'
            knot['added_value'] = file2[key]

        else:
            if (
                not isinstance(file1[key], dict) or 
                not isinstance(file2[key], dict)
            ):

                if file1[key] == file2[key]:
                    knot['type'] = 'unchanged'
                    knot['value'] = file1[key]
                else:
                    knot['type'] = 'changed'
                    knot['removed_value'] = file1[key]
                    knot['added_value'] = file2[key]
            else:
                knot['type'] = 'nested'
                knot['children'] = build_diff(file1[key], file2[key])

        prepared_data.append(knot)

    return prepared_data
