import pytest
from main import Handler, main


@pytest.mark.parametrize(
    "list_parse, filter, expected_data, expected_filter",
    [
        (
            [
                {
                    "student_name": "Савельева Анастасия",
                    "subject": "Физика",
                    "teacher_name": "Сидоров Иван",
                    "date": "2023-11-01",
                    "grade": "4",
                }
            ],
            "average",
            [("Савельева Анастасия", 4.0)],
            ["student_name", "grade"],
        ),
        (
            [
                {
                    "student_name": "Савельева Анастасия",
                    "subject": "Физика",
                    "teacher_name": "Сидоров Иван",
                    "date": "2023-11-01",
                    "grade": "4",
                },
                {
                    "student_name": "Савельева Анастасия",
                    "subject": "Физика",
                    "teacher_name": "Сидоров Иван",
                    "date": "2023-11-01",
                    "grade": "4",
                },
                {
                    "student_name": "Власова Алина",
                    "subject": "Биология",
                    "teacher_name": "Ткаченко Наталья",
                    "date": "2023-10-15",
                    "grade": "5",
                },
            ],
            "average",
            [("Савельева Анастасия", 4.0), ("Власова Алина", 5.0)],
            ["student_name", "grade"],
        ),
    ],
)
def test_func_report(list_parse, filter, expected_data, expected_filter):
    th = Handler(list_parse, filter)
    result_data, result_filter = th.func_report()
    assert result_data == expected_data
    assert result_filter == expected_filter


@pytest.mark.parametrize(
    "list_parse, filter, key_l, value_l, answer",
    [
        (
            [
                {
                    "student_name": "Калинина Ольга",
                    "subject": "Английский язык",
                    "teacher_name": "Ковалева Анна",
                    "date": "2023-10-22",
                    "grade": "5",
                }
            ],
            "average",
            "student_name",
            "grade",
            {"Калинина Ольга": ["5"]},
        ),
    ],
)
def test_func_list(list_parse, filter, key_l, value_l, answer):
    th = Handler(list_parse, filter)
    th.func_list(key_l, value_l)
    assert th.list_stud == answer
