from gendiff.module_diff import diff_get_marker, diff_get_key, diff_get_value, diff_get_children, diff_have_children

TRANSLATE_SIGNS = {"-": "- ", "+": "+ ", "=": "","*": ""}

def stylish(value, replacer=' ', spaces_count=4):

    def add_replacer(level, ending = ''):
        return replacer * (spaces_count * level - len(ending)) + ending
    
    def normalize_value(value):
        if value is None:
            return 'null'
        elif isinstance(value, bool):
            return str(value).lower()
        else:
            return str(value)
        
    def unwrap_dict(value, level):
        result = ''
        for key, val in value.items():
            if isinstance(val, dict):
                result += f'{add_replacer(level)}{key}: {{\n{unwrap_dict(val, level + 1)}{add_replacer(level)}}}\n'
            else:
                result+=f'{add_replacer(level)}{key}: {normalize_value(val)}\n'
        return result
             
    def walk(node, level):
        result = ''
        for item in node.items():
            #print(f'key {diff_get_key(item)} item: {item}')            
            marker =  diff_get_marker(item) 
            if diff_have_children(item):             
                result+=f'{add_replacer(level, TRANSLATE_SIGNS[marker])}{diff_get_key(item)}: {{\n{walk(diff_get_children(item), level + 1)}{add_replacer(level)}}}\n'
            else:
                if isinstance(diff_get_value(item), dict):
                    result+=f'{add_replacer(level,TRANSLATE_SIGNS[marker])}{diff_get_key(item)}: {{\n{unwrap_dict(diff_get_value(item), level + 1)}{add_replacer(level)}}}\n'
                else:
                    result+=f'{add_replacer(level,TRANSLATE_SIGNS[marker])}{diff_get_key(item)}: {normalize_value(diff_get_value(item))}\n'
                
        return result

    return f'{{\n{walk(value, 1)}}}'

def plain(value):
    pass