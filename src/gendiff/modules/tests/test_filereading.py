from gendiff.modules.file_reading import read_json_file


def test_read_json_file():
    data = read_json_file('data/file1.json')
    assert isinstance(data, dict)