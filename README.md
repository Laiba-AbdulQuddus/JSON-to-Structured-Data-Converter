
````markdown
# JSON Converter

A Python-based tool that reads JSON/NDJSON files, inspects their schema, flattens nested data, and exports the results to CSV and Parquet.

## Features

- Supports JSON array and NDJSON formats
- Automatically detects input format
- Inspects and displays schema
- Flattens nested objects using `__`
- Converts arrays to pipe-separated strings
- Handles missing keys with `None`
- Displays parsing statistics
- Exports CSV and Parquet files

## Project Structure

```text
project_04_json_converter/
├── data/
│   └── records.json
├── output/
│   ├── output_flat.csv
│   └── output_flat.parquet
├── converter.py
├── flattener.py
├── config.py
├── requirements.txt
└── README.md
````

## Requirements

* Python 3.x
* pandas
* pyarrow

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

Activate the virtual environment:

```powershell
venv\Scripts\Activate.ps1
```

Run the converter:

```bash
python converter.py
```

## Output

The flattened data is saved as:

* `output/output_flat.csv`
* `output/output_flat.parquet`

