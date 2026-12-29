# модуль форматирования различий, на вход подаются данные словарей, 
# возвращается строка, которая выводится в основном модуле

import json

from gendiff.diff import (
    diff_get_children,
    diff_get_key,
    diff_get_new,
    diff_get_old,
    diff_get_status,
)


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


def stylish(diff, depth=0):
    indent = '    ' * depth
    lines = ['{']
    for node in diff.values():
        key = diff_get_key(node)
        status = diff_get_status(node)
        if status == 'unchanged':
            lines.append(f"{indent}    {key}: "
                    f"{stringify_value(diff_get_old(node), depth + 1)}"
                    )
        elif status == 'removed':
            lines.append(f"{indent}  - {key}: "
                    f"{stringify_value(diff_get_old(node), depth + 1)}"
                    )
        elif status == 'added':
            lines.append(f"{indent}  + {key}: "
                    f"{stringify_value(diff_get_new(node), depth + 1)}"
                    )
        elif status == 'updated':
            lines.append(f"{indent}  - {key}: "
                    f"{stringify_value(diff_get_old(node), depth + 1)}"
                    f"\n"
                    f"{indent}  + {key}: "
                    f"{stringify_value(diff_get_new(node), depth + 1)}"
                    )
        else:  # nested
            lines.append(f"{indent}    {key}: "
                    f"{stylish(diff_get_children(node), depth + 1)}"
                    )
    lines.append(indent + '}')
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


def plain(diff):
    def walk(nodes, path=''):
        lines = []
        for node in nodes.values():
            full_path = f"{path}.{node['key']}" if path else node['key']
            status = diff_get_status(node)
            if status == 'unchanged':
                continue
            if status == 'nested':
                lines.extend(walk(diff_get_children(node), full_path))
            elif status == 'added':
                lines.append(f"Property '{full_path}' "
                    f"was added with value: "
                    f"{to_plain(diff_get_new(node))}"
                )
            elif status == 'removed':
                lines.append(f"Property '{full_path}' was removed")
            else:
                lines.append(
                    f"Property '{full_path}' was updated. "
                    f"From {to_plain(diff_get_old(node))}"
                    f" to {to_plain(diff_get_new(node))}"
                )
        return lines
    return '\n'.join(walk(diff))


def node_to_json(node):
    """Преобразует узел в словарь c нужными полями, убирая пустые."""
    status = diff_get_status(node)
    result = {'status': status}
    if status == 'nested':
        result['children'] = {
            key: node_to_json(child)
            for key, child in diff_get_children(node).items()
        }
    else:
        if status in ('removed', 'updated', 'unchanged'):
            result['old_value'] = diff_get_old(node)
        if status in ('added', 'updated'):
            result['new_value'] = diff_get_new(node)
    return result


def to_json(diff):
    tree = {key: node_to_json(node) for key, node in diff.items()}
    return json.dumps(tree, indent=4)


FORMATTERS = {
    'stylish': stylish,
    'plain': plain,
    'json': to_json,
}


def get_formatter(format_name):
    if format_name not in FORMATTERS:
        raise ValueError(f'Unknown format: {format_name}')
    return FORMATTERS[format_name]