import pytest
import csv
from handler_list import Handler


@pytest.fixture
def file_csv(tmp_path):

    data = [
        {"name": "iphone 15 pro", "brand": "apple", "price": "999", "rating": 4.9},
        {
            "name": "galaxy s23 ultra",
            "brand": "samsung",
            "price": "1199",
            "rating": 4.8,
        },
        {"name": "redmi note 12", "brand": "xiaomi", "price": "199", "rating": 4.6},
        {"name": "iiphone 14", "brand": "apple", "price": "799", "rating": 4.7},
        {"name": "galaxy a54", "brand": "samsung", "price": "349", "rating": 4.2},
    ]

    csv_file = tmp_path / "products.csv"
    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        write_file = csv.DictWriter(
            file, fieldnames=["name", "brand", "price", "rating"]
        )
        write_file.writeheader()
        write_file.writerows(data)
    return csv_file


@pytest.fixture
def list_data_file(file_csv):
    list_prod = []
    with open(file_csv, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        list_prod.extend(reader)
    return list_prod
