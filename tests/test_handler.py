import pytest
from handler_list import Handler


@pytest.mark.parametrize(
    "filter, my_data, my_columns",
    [
        (
            "average",
            [("samsung", 4.5), ("xiaomi", 4.6), ("apple", 4.8)],
            ["brand", "rating"],
        )
    ],
)
def test_func_report(list_data_file, filter, my_data, my_columns):
    th = Handler(list_data_file, filter)
    new_list, columns = th.func_report()
    assert new_list == my_data
    assert columns == my_columns


@pytest.mark.parametrize(
    "list, filter, key_l, value_l, answer",
    [
        (
            [
                {
                    "name": "galaxy s23 ultra",
                    "brand": "samsung",
                    "price": "1199",
                    "rating": 4.8,
                }
            ],
            "average",
            "brand",
            "rating",
            {"samsung": [4.8]},
        )
    ],
)
def test_func_list(list, filter, key_l, value_l, answer):
    th = Handler(list, filter)
    th.func_list(key_l, value_l)
    assert th.list_prod == answer
