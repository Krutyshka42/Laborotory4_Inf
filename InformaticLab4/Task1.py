from MustTask import parse_ini

def ron_string(text):
    escapes = {'"': r'\"', "\\": r"\\", "\n": r"\n", "\r": r"\r", "\t": r"\t"}
    result = '"'

    for char in text:
        if char in escapes:
            result += escapes[char]
        elif char.isprintable():
            result += char
        else:
            result += f"\\u{{{ord(char):x}}}"

    result += '"'
    return result


def to_ron(sections):
    lines = ["{"]

    for section_name, fields in sections.items():
        lines.append(f"    {ron_string(section_name)}: {{")

        for key, value in fields.items():
            lines.append(f"        {ron_string(key)}: {ron_string(value)},")

        lines.append("    },")

    lines.append("}")
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    with open("schedule.ini", encoding="utf-8") as source:
        schedule = parse_ini(source)

    with open("schedule1.ron", "w", encoding="utf-8") as output:
        output.write(to_ron(schedule))