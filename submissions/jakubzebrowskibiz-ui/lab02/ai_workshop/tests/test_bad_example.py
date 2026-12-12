import pytest
from bad_example import average_age


def test_average_age_basic_case():
    records = [
        {'name': 'Anna', 'age': 20},
        {'name': 'Jan', 'age': 30},
    ]
    assert average_age(records) == 25


def test_average_age_empty_list():
    with pytest.raises(Exception):
        average_age([])


def test_average_age_records_with_more_keys_than_records():
    # test z oryginału przechodził przypadkiem: len(record) == 2 == len(records)
    records = [
        {'name': 'Anna', 'age': 21, 'city': 'Katowice'},
        {'name': 'Piotr', 'age': 23, 'city': 'Gliwice'},
        {'name': 'Maria', 'age': 25, 'city': 'Zabrze'},
    ]
    assert average_age(records) == 23


def test_average_age_empty_list_is_value_error():
    with pytest.raises(ValueError):
        average_age([])
