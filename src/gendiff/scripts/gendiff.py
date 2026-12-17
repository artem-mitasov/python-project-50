import argparse
from pathlib import Path

from gendiff.scripts.parser import parse_data


def main():
    parser = argparse.ArgumentParser(
        description="Compares two configuration files and shows a difference."
    )
    parser.add_argument('-f', '--format', help='set format of output')
    parser.add_argument("first_file")
    parser.add_argument("second_file")
    
    filepath = parser.parse_args()
    
    print(generate_diff(filepath.first_file, filepath.second_file))


def generate_diff(filepath1, filepath2):

    file1 = parse_data(*extract_content_format(filepath1))
    file2 = parse_data(*extract_content_format(filepath2))

    MISSING = object()  # introducing missing_flag
        
    # collecting all data from both filet to one dict
    combined_data = combine_data_from_files(file1, file2, MISSING)
    
    # formatting data types to string
    formatted_data = format_to_string(combined_data, MISSING)
            
    # generating result string
    result = generate_result(formatted_data, MISSING)
    
    return result


def extract_content_format(filepath):
    content = open(filepath).read()
    file_format = Path(filepath).suffix
    if file_format == '.yml':
        file_format = '.yaml'
    return content, file_format


def combine_data_from_files(file1, file2, missing_flag):
    combined_data = {}
    
    keys = set(file1) | set(file2)
    
    for key in sorted(keys):
        if key in file1:
            combined_data[key] = [file1[key]]
        else:
            combined_data[key] = [missing_flag]
        if key in file2:
            combined_data[key].append(file2[key])
        else:
            combined_data[key].append(missing_flag)

    return combined_data


def format_to_string(combined_data, missing_flag):
    formatted_data = {}
    for key, value in combined_data.items():
        formatted_data[key] = []
        for item in value:
            if item is missing_flag:
                formatted_data[key].append(missing_flag)
            elif isinstance(item, bool):
                formatted_data[key].append(str(item).lower())
            else:
                formatted_data[key].append(str(item))
    return formatted_data              


def generate_result(formatted_data, missing_flag):
    result_string = ""
    for key, value in formatted_data.items():
        if missing_flag not in value:
            if value[0] == value[1]:
                result_string += f'    {key}: {value[0]}\n'
            else:
                result_string += f'  - {key}: {value[0]}\n'
                result_string += f'  + {key}: {value[1]}\n'
        else:
            if value[0] is missing_flag:
                result_string += f'  + {key}: {value[1]}\n'
            else:
                result_string += f'  - {key}: {value[0]}\n'

    return f"{{\n{result_string}}}"
    

if __name__ == "__main__":
    main()


               

