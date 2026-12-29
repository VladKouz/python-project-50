def to_str(value):
    if value is None:
        return 'null'
    if value is True:
        return 'true'
    if value is False:
        return 'false'
    return str(value)


def stringify_value(value, depth):
    if not isinstance(value, dict):
        return to_str(value)
    if not value:
        return '{}'
    current_indent = '    ' * depth
    lines = ['{']
    for key, val in value.items():
        lines.append(f"{current_indent}    {key}: "
                     f"{stringify_value(val, depth + 1)}")
    lines.append(f"{current_indent}}}")
    return '\n'.join(lines)


def to_plain(value):
    if isinstance(value, dict):
        return '[complex value]'
    if value is True:
        return 'true'
    if value is False:
        return 'false'
    if value is None:
        return 'null'
    if isinstance(value, str):
        return f"'{value}'"
    return str(value)