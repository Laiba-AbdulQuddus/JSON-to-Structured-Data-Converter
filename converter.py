import json
import pandas as pd
import config
import flattener


def format_checking():
    try:
        file_format = None

        with open(config.INPUT_PATH, "r") as file:

            content = file.read().lstrip()
            file.seek(0)

            if not content:
                raise ValueError

            first_char = content[0]

            if first_char == "[":
                file_format = "Array"
            elif first_char == "{":
                file_format = "NDJSON"

            else:
                raise ValueError

            if file_format == "Array":
                data = json.load(file)

            elif file_format == "NDJSON":
                data = []
                for line in file:
                    if line.strip():
                        obj = json.loads(line)
                        data.append(obj)

        return data

    except FileNotFoundError:
        return "File does not exist."

    except json.JSONDecodeError:
        return "Invalid JSON format."

    except ValueError:
        return "File is empty or has an invalid format."


def schema_inspection(data):
    print("\n=== Schema ===\n")

    def nested_obj(line):
        for key in line:
            if type(line[key]).__name__ == "str":
                print(f"{key} : string")
            if type(line[key]).__name__ == "bool":
                print(f"{key} : Boolean")
            if type(line[key]).__name__ == "int":
                print(f"{key} : integer")
            if type(line[key]).__name__ == "float":
                print(f"{key} : Float")
            if type(line[key]).__name__ == "NoneType":
                print(f"{key} : None")
            elif type(line[key]).__name__ == "list":
                print(f"{key} : array")
            elif type(line[key]).__name__ == "dict":
                print(f"{key} : object")
                nested_obj(line[key])

    nested_obj(data[0])


def parsing_stats(data, flattened_data):
    total_records = len(data)
    successful_records = len(flattened_data)
    failed_records = total_records - successful_records

    print("\n=== Parsing Statistics ===")
    print(f"Total Records: {total_records}")
    print(f"Successful: {successful_records}")
    print(f"Failed/Skipped: {failed_records}")


def write_output(flattened_data):
    df = pd.DataFrame(flattened_data)
    df.to_csv(config.CSV_OUTPUT_PATH, index=False)
    df.to_parquet(config.PARQUET_OUTPUT_PATH, index=False)


def main():
    data = format_checking()
    schema_inspection(data)
    flattened_data = flattener.flatten_nested_obj(data)

    parsing_stats(data, flattened_data)
    write_output(flattened_data)


main()
