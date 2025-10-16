import argparse


class ParseLine:

    @classmethod
    def func_parse(cls):
        parser = argparse.ArgumentParser()
        parser.add_argument("--files", nargs="*")
        parser.add_argument("--report", choices=["average"])
        return parser.parse_args()
