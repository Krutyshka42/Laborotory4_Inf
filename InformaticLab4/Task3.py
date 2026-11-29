from MustTask import parse_ini
def xml_escape(text):
    escapes = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&apos;",
        "\t": "&#9;",
        "\n": "&#10;",
        "\r": "&#13;",
    }
    result = ""

    for char in text:
        code = ord(char)
        allowed = (
            char in "\t\n\r"
            or 0x20 <= code <= 0xD7FF
            or 0xE000 <= code <= 0xFFFD
            or 0x10000 <= code <= 0x10FFFF
        )
        if not allowed:
            raise ValueError(f"XML 1.0 не допускает символ U+{code:04X}")

        result += escapes.get(char, char)

    return result


def to_xml(sections):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', "<schedule>"]

    for section_name, fields in sections.items():
        lines.append(f'    <section name="{xml_escape(section_name)}">')

        for key, value in fields.items():
            escaped_key = xml_escape(key)
            escaped_value = xml_escape(value)
            lines.append(f'        <entry key="{escaped_key}">{escaped_value}</entry>')

        lines.append("    </section>")

    lines.append("</schedule>")
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    with open("schedule.ini", encoding="utf-8") as source:
        schedule = parse_ini(source)
    xml_text = to_xml(schedule)

    with open("schedule.xml", "w", encoding="utf-8") as output:
        output.write(xml_text)
