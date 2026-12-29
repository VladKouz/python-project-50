import json

from gendiff.diff import (
    diff_get_children,
    diff_get_new,
    diff_get_old,
    diff_get_status,
)


def node_to_json(node):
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
