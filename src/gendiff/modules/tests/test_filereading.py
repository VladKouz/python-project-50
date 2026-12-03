from gendiff.modules.file_reading import read_json_file

FILE_PATH = 'src/gendiff/modules/tests/test_data/file1.json'


def test_read_json_file():
    expected = {'host': 'hexlet.io', 'timeout': 50, 'proxy': '123.234.53.22', 'follow': False}
    data = read_json_file(FILE_PATH)
    assert isinstance(data, dict)
    assert data == expected
