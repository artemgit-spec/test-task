import csv
from tabulate import tabulate
from handler_list import Handler
from parse_script import ParseLine


def run(file, report):
    my_list_prod: list = []
    for f in file:
        with open(f, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            my_list_prod.extend(reader)
    my_handler = Handler(my_list_prod, report)
    new_list, columns = my_handler.func_report()
    return new_list, columns


def main():
    args = ParseLine.func_parse()

    try:
        my_list, my_columns = run(args.files, args.report)
        print_result = tabulate(my_list, headers=my_columns)
    except FileNotFoundError:
        print_result = "Нет нужных файлов"
    finally:
        print(print_result)


if __name__ == "__main__":
    main()
