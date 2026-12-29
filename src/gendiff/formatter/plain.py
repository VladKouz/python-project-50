from gendiff.diff import (
    diff_get_children,
    diff_get_new,
    diff_get_old,
    diff_get_status,
)
from gendiff.formatter.value import to_plain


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
                lines.append(
                    f"Property '{full_path}' "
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
