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
    
    file1 = json.load(open(filepath.first_file))
    file2 = json.load(open(filepath.second_file))

    

if __name__ == "__main__":
    main()