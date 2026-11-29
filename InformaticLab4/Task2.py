from configparser import ConfigParser

import pyron


config = ConfigParser(
    interpolation=None,
    delimiters=("=",),
    default_section="",
)
config.optionxform = str

with open("schedule.ini", encoding="utf-8") as source:
    config.read_file(source)

schedule = {name: dict(config[name]) for name in config.sections()}

with open("schedule2.ron", "w", encoding="utf-8") as output:
    output.write(pyron.to_string(schedule) + "\n")

result1 = pyron.load("schedule1.ron")
result2 = pyron.load("schedule2.ron")

print("Данные совпадают:", result1 == result2==schedule)