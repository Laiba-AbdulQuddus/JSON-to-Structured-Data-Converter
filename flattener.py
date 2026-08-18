import config


def flatten_nested_obj(data):
    print("==== Flatten Nested Objects ====")
    flattened_data = []
    for line in data:
        flat_line = {}
        if line is None:
            continue
        else:
            for key in line:

                def deep_nested_obj(line, parent_key):
                    if type(line).__name__ == "dict":
                        
                        for i in line:
                            if parent_key:
                                current_path = f"{parent_key}{config.SEPARATOR}{i}"
                            else:
                                current_path = i

                            if type(line[i]).__name__ == "dict":
                                deep_nested_obj(line[i], current_path)
                            else:
                                flat_line[current_path] = line[i]


                def deep_nested_list(line, current_path):
                    if type(line).__name__ == "list":
                        if not line:
                            return []
                        d_types = []
                        values = []
                        for i in line:
                            if (
                                type(i).__name__ == "str"
                                or type(i).__name__ == "bool"
                                or type(i).__name__ == "int"
                                or type(i).__name__ == "float"
                                or type(i).__name__ == "NoneType"
                            ):
                                d_types.append("basic")
                                values.append(i)

                            elif type(i).__name__ == "list":
                                d_types.append("list")
                                values.extend(deep_nested_list(i, current_path))

                            elif type(i).__name__ == "dict":
                                d_types.append("dict")
                                deep_nested_obj(i, current_path)

                        if all(i == "basic" for i in d_types):
                            str_line = [str(word) for word in line]
                            flat_line[current_path] = " | ".join(str_line)

                        elif "list" in d_types:
                            str_val = [str(val) for val in values]
                            flat_line[current_path] = " | ".join(str_val)
                                
                        elif "dict" in d_types:
                            grouped = {}
                            for i in line:
                               if type(i).__name__ == "dict":
                                    for key, value in i.items():
                                        if key not in grouped:
                                            grouped[key] = []
                                        grouped[key].append(value)
                            for key, value in grouped.items():
                                str_val = [str(item) for item in value]
                                group_key = f"{current_path}{config.SEPARATOR}{key}"
                                flat_line[group_key] = " | ".join(str_val)
                            
                    return values
                    
                if type(line[key]).__name__ == "dict":
                    deep_nested_obj(line, "")
                elif type(line[key]).__name__ == "list":
                    deep_nested_list(line[key], key)
                else:
                    flat_line[key] = line[key]

        flattened_data.append(flat_line)
        all_keys = set()
        for i in flattened_data:
            all_keys.update(i.keys())
        for i in flattened_data:
            for key in all_keys:
                if key not in i:
                    i[key] = None

    return flattened_data
                    