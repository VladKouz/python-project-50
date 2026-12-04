
'''
diff = {dif_marker+str(key): {'key': str,
        'diff_marker': str, # + - = * 
        'value' = any,
        'children' = dict},
        }
'''

def diff_gen_element(key, diff_marker, element):
    if isinstance(element, dict) and diff_marker == "*":
        value, children = None, element
    else:
        value, children = element, None
    return {diff_marker+str(key): {'key': key, 'marker': diff_marker, 'value': value, 'children': children}}

def diff_add(diff, diff_element):
    diff.update(diff_element)

def diff_have_children(diff_element):
    return diff_element[1]['children'] is not None

def diff_get_key(diff_element):
    return diff_element[1]['key']

def diff_get_marker(diff_element):
    return diff_element[1]['marker']

def diff_get_value(diff_element):
    return diff_element[1]['value']

def diff_get_children(diff_element):
    return diff_element[1]['children']

