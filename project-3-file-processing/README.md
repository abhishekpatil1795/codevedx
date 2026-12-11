# File Handling & Data Processing System

A Python CSV processor that validates student marks data, filters records, sorts them, summarizes results, and exports a new CSV.

## Features

- Read UTF-8 CSV files with `student_id`, `name`, and `marks` columns.
- Validate missing fields, numeric marks, and the 0–100 marks range.
- Filter students at or above a selected threshold.
- Sort records by marks in descending order.
- Calculate count, average, highest, and lowest marks.
- Export clean results to a new CSV file.
- Handle missing files and permission errors with clear messages.

## Requirements and run

- Python 3.10 or newer
- No external packages

```bash
python main.py
```

Use the included sample file at `sample-data/students.csv` when prompted for an input path.

## Sample data

The sample contains five student records and can be used to demonstrate filtering, sorting, and summary calculations.

## Future improvements

- Add command-line arguments for non-interactive batch runs.
- Support additional CSV columns without losing them during export.
- Add charts for score distributions.

