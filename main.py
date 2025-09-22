import argparse
from tabulate import tabulate
import csv

from handler_list import Handler


def main():
    my_list_stud = []
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="*")
    parser.add_argument("--report", choices=["average"])
    args = parser.parse_args()
    for file in args.files:
        with open(file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            my_list_stud.extend(reader)

    my_handler = Handler(my_list_stud, args.report)
    new_list, columns = my_handler.func_report()
    print(tabulate(new_list, headers=columns))


if __name__ == "__main__":
    main()
# python main.py --files students1.csv students2.csv --report average
