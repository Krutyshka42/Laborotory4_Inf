def parse_ini(lines):
    sections = {}
    current_section = None

    for line_number, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()

        if not line or line[0] in ("#",";"):
            continue

        if line[0] == "[":
            if line[-1] != "]":
                raise ValueError(f"Строка {line_number}: ожидается закрывающая скобка ]")

            name = line[1:-1].strip()
            if not name or "[" in name or "]" in name:
                raise ValueError(f"Строка {line_number}: некорректное имя секции")
            if name in sections:
                raise ValueError(f"Строка {line_number}: секция [{name}] уже объявлена")

            current_section = {}
            sections[name] = current_section
            continue

        if not "=" in line:
            raise ValueError(f"Строка {line_number}: ожидается запись ключ = значение")

        key, value = line.split("=",1)
        key = key.strip()

        if not key:
            raise ValueError(f"Строка {line_number}: пустой ключ")
        if current_section is None:
            raise ValueError(f"Строка {line_number}: запись находится вне секции")
        if key in current_section:
            raise ValueError(f"Строка {line_number}: ключ {key!r} уже есть в секции")

        current_section[key] = value.strip()

    return sections

if __name__ == "__main__":
    with open("schedule.ini", encoding="utf-8") as source:
        schedule = parse_ini(source)

    print(schedule)