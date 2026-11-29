from configparser import ConfigParser
from io import StringIO
from statistics import median
from time import perf_counter

import pyron

from MustTask import parse_ini
from Task1 import to_ron
from Task3 import to_xml


def manual_ini(text):
    return parse_ini(StringIO(text))


def manual_ron(text):
    return to_ron(manual_ini(text))


def library_ron(text):
    config = ConfigParser(
        interpolation=None,
        delimiters=("=",),
        default_section="",
    )
    config.optionxform = str
    config.read_file(StringIO(text))

    schedule = {name: dict(config[name]) for name in config.sections()}
    return pyron.to_string(schedule) + "\n"


def manual_xml(text):
    return to_xml(manual_ini(text))


def do_100(convert, text):
    start = perf_counter()

    for _ in range(100):
        convert(text)

    return (perf_counter() - start) * 1000


with open("schedule.ini", encoding="utf-8") as source:
    text = source.read()

versions = {
    "INI > словарь": manual_ini,
    "Доп 1: INI > RON вручную": manual_ron,
    "Доп 2: INI > RON с библиотеками": library_ron,
    "Доп 3: INI > XML вручную": manual_xml,
}

for name, convert in versions.items():
    samples = [do_100(convert, text) for _ in range(100)]
    print(f"{name}: {median(samples):.3f} мс за 100 запусков")