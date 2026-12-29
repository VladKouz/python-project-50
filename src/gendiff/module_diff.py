# абстракция работы c различиями между файлами

def diff_gen_element(key, 
                    status,
                    old_value=None,
                    new_value=None,
                    children=None):
    # status = # 'added' | 'removed' | 'updated' | 'unchanged' | 'nested'
    # только для 'nested' (мы ищем различия y детей)
    return {
        'key': key,
        'status': status,
        'old_value': old_value,
        'new_value': new_value,
        'children': children,
    }


def diff_add(diff, node):
    diff[node['key']] = node


def diff_get_key(node):
    return node['key']


def diff_get_status(node):
    return node['status']


def diff_get_old(node):
    return node['old_value']


def diff_get_new(node):
    return node['new_value']


def diff_get_children(node):
    return node['children']


def diff_have_children(node):
    return node['children'] is not None

