from gendiff.diff import (
    diff_get_children,
    diff_get_key,
    diff_get_new,
    diff_get_old,
    diff_get_status,
)
from gendiff.formatter.value import stringify_value


def stylish(diff, depth=0):
    indent = '    ' * depth
    lines = ['{']
    for node in diff.values():
        key = diff_get_key(node)
        status = diff_get_status(node)
        if status == 'unchanged':
            lines.append(
                f"{indent}    {key}: "
                f"{stringify_value(diff_get_old(node), depth + 1)}"
            )
        elif status == 'removed':
            lines.append(
                f"{indent}  - {key}: "
                f"{stringify_value(diff_get_old(node), depth + 1)}"
            )
        elif status == 'added':
            lines.append(
                f"{indent}  + {key}: "
                f"{stringify_value(diff_get_new(node), depth + 1)}"
            )
        elif status == 'updated':
            lines.append(
                f"{indent}  - {key}: "
                f"{stringify_value(diff_get_old(node), depth + 1)}"
                f"\n"
                f"{indent}  + {key}: "
                f"{stringify_value(diff_get_new(node), depth + 1)}"
            )
        else:
            lines.append(
                f"{indent}    {key}: "
                f"{stylish(diff_get_children(node), depth + 1)}"
            )
    lines.append(indent + '}')
    return '\n'.join(lines)
