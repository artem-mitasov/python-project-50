import pytest
from pathlib import Path
from gendiff import generate_diff
from gendiff.formatters import formatters



TEST_DATA_PATH = Path('tests/test_data')

file_list = [
    ('json_file1.json', 'json_file2.json', 'result1.txt'),
    ('json_file1.json', 'json_file1.json', 'result2.txt'),
    ('json_file3.json', 'json_file3.json', 'result3.txt'),
    ('json_file3.json', 'json_file2.json', 'result4.txt'),
    ('json_file1.json', 'json_file3.json', 'result5.txt'),
    ('nested_file1.json', 'nested_file2.json', 'result6.txt'),
    ('nested_file3.json', 'nested_file4.json', 'result7.txt'),
    ('yaml_file1.yml', 'yaml_file2.yml', 'result1.txt'),
    ('yaml_file1.yml', 'yaml_file1.yml', 'result2.txt'),
    ('yaml_file3.yml', 'yaml_file3.yml', 'result3.txt'),
    ('yaml_file3.yml', 'yaml_file2.yml', 'result4.txt'),
    ('yaml_file1.yml', 'yaml_file3.yml', 'result5.txt'),
    ('nested_file1.yml', 'nested_file2.yml', 'result6.txt'),
    ('nested_file3.yml', 'nested_file4.yml', 'result7.txt'),
]

@pytest.mark.parametrize('first_file, second_file, expected', file_list)
def test_generate_diff(first_file, second_file, expected):
    actual = generate_diff(
        TEST_DATA_PATH / first_file,
        TEST_DATA_PATH / second_file
        )

    expected_output = (TEST_DATA_PATH / expected).read_text()

    assert actual == expected_output


plain_file_list = [
    ('nested_file3.json', 'nested_file4.json', 'result8.txt'),
    ('nested_file3.yml', 'nested_file4.yml', 'result8.txt')
]

# testing plain formatter
@pytest.mark.parametrize('first_file, second_file, expected', plain_file_list)
def test_generate_diff_plain(first_file, second_file, expected):
    actual = generate_diff(
        TEST_DATA_PATH / first_file,
        TEST_DATA_PATH / second_file,
        'plain'
        )

    expected_output = (TEST_DATA_PATH / expected).read_text()

    assert actual == expected_output

# testing ValueError for wrong format value
def test_wrong_format_value():
    available_formats = ', '.join(formatters.keys())
    with pytest.raises(ValueError) as error:
        generate_diff(
            TEST_DATA_PATH / 'json_file1.json',
            TEST_DATA_PATH / 'json_file2.json',
            666
        )
    assert str(error.value) == (
        f"Unknown format: '666'. Available formats: {available_formats}"
    )