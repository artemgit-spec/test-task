import pytest
from main import run


@pytest.mark.parametrize(
    "filter,test_list, test_columns",
    [
        (
            "average",
            [("samsung", 4.5), ("xiaomi", 4.6), ("apple", 4.8)],
            ["brand", "rating"],
        )
    ],
)
def test_run(file_csv, filter, test_list, test_columns):
    result_list, result_column = run(file_csv, filter)
    assert result_list == test_list
    assert result_column == test_columns
