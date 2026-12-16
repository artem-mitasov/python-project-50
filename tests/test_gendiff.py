import pytest
from pathlib import Path
from gendiff import generate_diff


TEST_DATA_PATH = Path('tests/test_data')

file_list = [
    ('file1.json', 'file2.json', 'result1.txt'),
    ('file1.json', 'file1.json', 'result2.txt'),
    ('file3.json', 'file3.json', 'result3.txt'),
    ('file3.json', 'file2.json', 'result4.txt'),
    ('file1.json', 'file3.json', 'result5.txt'),
]

@pytest.mark.parametrize('first_file, second_file, expected', file_list)
def test_generate_diff(first_file, second_file, expected):
    actual = generate_diff(
        TEST_DATA_PATH / first_file,
        TEST_DATA_PATH / second_file
        )

    expected = (TEST_DATA_PATH / expected).read_text()

    assert actual == expected

    
# def test_generate_diff():

#     expected = (
#         "{\n"
#         "  - follow: false\n"
#         "    host: hexlet.io\n"
#         "  - proxy: 123.234.53.22\n"
#         "  - timeout: 50\n"
#         "  + timeout: 20\n"
#         "  + verbose: true\n"
#         "}"
#     )
#     assert generate_diff(
#         'tests/test_data/file1.json',
#         'tests/test_data/file2.json'
#     ) == expected
    

# def test_identical_files_generate_diff():

#     expected = (
#         "{\n"
#         "    follow: false\n"
#         "    host: hexlet.io\n"
#         "    proxy: 123.234.53.22\n"
#         "    timeout: 50\n"
#         "}"
#     )
#     assert generate_diff(
#         'tests/test_data/file1.json',
#         'tests/test_data/file1.json'
#     ) == expected

# def test_empty_files_generate_diff():

#     expected = (
#         "{\n"
#         "}"
#     )
#     assert generate_diff(
#         'tests/test_data/file3.json',
#         'tests/test_data/file3.json'
#     ) == expected


# def test_first_empty_file_generate_diff():

#     expected = (
#         "{\n"
#         "  + host: hexlet.io\n"
#         "  + timeout: 20\n"
#         "  + verbose: true\n"
#         "}"
#     )
#     assert generate_diff(
#         'tests/test_data/file3.json',
#         'tests/test_data/file2.json'
#     ) == expected


# def test_second_empty_file_generate_diff():

#     expected = (
#         "{\n"
#         "  - follow: false\n"
#         "  - host: hexlet.io\n"
#         "  - proxy: 123.234.53.22\n"
#         "  - timeout: 50\n"
#         "}"
#     )
#     assert generate_diff(
#         'tests/test_data/file1.json',
#         'tests/test_data/file3.json'
#     ) == expected
