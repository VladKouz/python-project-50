from gendiff.modules.generate_diff import generate_diff
import pytest

def test_generate_diff():
    file1 = {"key1": "value1", "key2": "value2"}
    file2 = {"key1": "value1", "key2": "value3", "key3": "value4"}
    diff = generate_diff(file1, file2)
    assert isinstance(diff, str)
    assert "  key1: value1\n- key2: value2\n+ key2: value3\n+ key3: value4" == diff

    file1 = {"key2": "value1", "key1": "value2"}
    file2 = {"key2": "value1", "key1": "value3"}
    diff = generate_diff(file1, file2)
    assert isinstance(diff, str)
    assert "- key1: value2\n+ key1: value3\n  key2: value1\n" == diff
    

