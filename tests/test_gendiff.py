import pytest
from pathlib import Path
from gendiff import generate_diff
from gendiff.formatters import formatters



TEST_DATA_FILES_PATH = Path('tests/test_data/test_files')
TEST_DATA_RESULTS_PATH = Path('tests/test_data/results')

file_pairs = [
    ('plain_file1', 'plain_file2', 'result1'),
    ('plain_file1', 'empty_file', 'result2'),
    ('nested_file1', 'nested_file2', 'result3'),
    ('empty_file', 'nested_file2', 'result4'),
]

file_formats = ['json', 'yml']
formatters_list = ['plain', 'stylish', 'json', None]

@pytest.mark.parametrize('first_file, second_file, result', file_pairs)
@pytest.mark.parametrize('file_format', file_formats)
@pytest.mark.parametrize('formatter', formatters_list)
def test_generate_diff(first_file, second_file, result, file_format, formatter):

    if formatter is None:
        actual = generate_diff(
            TEST_DATA_FILES_PATH / f'{file_format}_files' / f'{first_file}.{file_format}',
            TEST_DATA_FILES_PATH / f'{file_format}_files' / f'{second_file}.{file_format}',
        )
    else:
        actual = generate_diff(
            TEST_DATA_FILES_PATH / f'{file_format}_files' / f'{first_file}.{file_format}',
            TEST_DATA_FILES_PATH / f'{file_format}_files' / f'{second_file}.{file_format}',
            formatter
        )

    prefix = 'stylish' if formatter is None else str(formatter)
    expected = (
        TEST_DATA_RESULTS_PATH / 
        f"{prefix}_results/{prefix}_{result}.txt"
        ).read_text()

    assert actual == expected



def test_wrong_format_value():
    available_formats = ', '.join(formatters.keys())
    with pytest.raises(ValueError) as error:
        generate_diff(
            TEST_DATA_FILES_PATH / 'json_files/plain_file1.json',
            TEST_DATA_FILES_PATH / 'json_files/plain_file2.json',
            666
        )
    assert str(error.value) == (
        f"Unknown format: '666'. Available formats: {available_formats}"
    )
