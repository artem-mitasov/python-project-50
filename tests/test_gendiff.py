import pytest
from pathlib import Path
from gendiff import generate_diff


TEST_DATA_PATH = Path('tests/test_data')

file_list = [
    ('json_file1.json', 'json_file2.json', 'result1.txt'),
    ('json_file1.json', 'json_file1.json', 'result2.txt'),
    ('json_file3.json', 'json_file3.json', 'result3.txt'),
    ('json_file3.json', 'json_file2.json', 'result4.txt'),
    ('json_file1.json', 'json_file3.json', 'result5.txt'),
    ('yaml_file1.yml', 'yaml_file2.yml', 'result1.txt'),
    ('yaml_file1.yml', 'yaml_file1.yml', 'result2.txt'),
    ('yaml_file3.yml', 'yaml_file3.yml', 'result3.txt'),
    ('yaml_file3.yml', 'yaml_file2.yml', 'result4.txt'),
    ('yaml_file1.yml', 'yaml_file3.yml', 'result5.txt'),
]

@pytest.mark.parametrize('first_file, second_file, expected', file_list)
def test_generate_diff(first_file, second_file, expected):
    actual = generate_diff(
        TEST_DATA_PATH / first_file,
        TEST_DATA_PATH / second_file
        )

    expected = (TEST_DATA_PATH / expected).read_text()

    assert actual == expected