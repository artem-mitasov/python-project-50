import argparse
import json


def main():
    parser = argparse.ArgumentParser(
        description = "Compares two configuration files and shows a difference."
    )
    parser.add_argument('-f', '--format', help = 'set format of output')
    parser.add_argument("first_file")
    parser.add_argument("second_file")
    
    filepath = parser.parse_args()
    
    print(generate_diff(filepath.first_file, filepath.second_file))
    

def generate_diff(filepath1, filepath2):

    file1 = json.load(open(filepath1))
    file2 = json.load(open(filepath2))
    

    combined = {}
    MISSING = object()
    keys = set(file1) | set(file2)

    for key in sorted(keys):
        if key in file1:
            combined[key] = [file1[key]]
        else:
            combined[key] = [MISSING]
        if key in file2:
            combined[key].append(file2[key])
        else:
            combined[key].append(MISSING)


    for key, value in combined.items():
        for index, item in enumerate(value):
            if item is not MISSING:
                value[index] = str(item).lower()
            
         
    res = "{\n"
    for key, value in combined.items():
        if MISSING not in value:
            if value[0] == value[1]:
                res += f'    {key}: {value[0]}\n'
            else:
                res += f'  - {key}: {value[0]}\n'
                res += f'  + {key}: {value[1]}\n'
        else:
            if value[0] is MISSING:
                res += f'  + {key}: {value[1]}\n'
            else:
                res += f'  - {key}: {value[0]}\n'

    res += "}"

    return res

    


 
if __name__ == "__main__":
    main()


               

