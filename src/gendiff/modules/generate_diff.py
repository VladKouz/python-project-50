def generate_diff(file1, file2):  
    diff = {}
    all_keys = sorted(set(file1.keys()) | set(file2.keys()))
    for key in all_keys:
        if key not in file1:
            diff[key] = {"+": file2[key]}
        elif key not in file2:
            diff[key] = {"-": file1[key]}
        elif file1[key] != file2[key]:
            diff[key] = {"-": file1[key], "+": file2[key]}
        else:
            diff[key] = {"=": file1[key]}
    
    TRANSLATE_SIGNS = {"-": "- ", "+": "+ ", "=": "  "}

    result = [] 
    for key, changes in diff.items():
        for sign, value in changes.items():
            result.append(f"{TRANSLATE_SIGNS[sign]}{key}: {value}")
    return "\n".join(result)