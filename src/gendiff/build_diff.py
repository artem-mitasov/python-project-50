def build_diff(data1, data2):
    prepared_data = []
    keys = set(data1) | set(data2)    
    for key in sorted(keys):
        node = {}
        node['key'] = key
        if key in data1 and (key not in data2):
            node['type'] = 'removed'
            node['removed_value'] = data1[key]
        elif key in data2 and (key not in data1):
            node['type'] = 'added'
            node['added_value'] = data2[key]
        else:
            if (
                not isinstance(data1[key], dict) or 
                not isinstance(data2[key], dict)
            ):
                if data1[key] == data2[key]:
                    node['type'] = 'unchanged'
                    node['value'] = data1[key]
                else:
                    node['type'] = 'changed'
                    node['removed_value'] = data1[key]
                    node['added_value'] = data2[key]
            else:
                node['type'] = 'nested'
                node['children'] = build_diff(data1[key], data2[key])
        prepared_data.append(node)
    return prepared_data
