"""CSV data processing utility for student marks."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable


REQUIRED_COLUMNS = {"student_id", "name", "marks"}


class DataProcessingError(ValueError):
    """Raised when an input CSV cannot be safely processed."""


def read_records(input_path: str | Path) -> list[dict[str, str | float]]:
    path = Path(input_path)
    try:
        with path.open("r", newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames is None or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
                missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
                raise DataProcessingError(f"Missing required columns: {', '.join(sorted(missing))}")
            records: list[dict[str, str | float]] = []
            for line_number, row in enumerate(reader, start=2):
                student_id = (row.get("student_id") or "").strip()
                name = (row.get("name") or "").strip()
                if not student_id or not name:
                    raise DataProcessingError(f"Line {line_number}: student_id and name are required.")
                try:
                    marks = float(row["marks"] or "")
                except (TypeError, ValueError) as error:
                    raise DataProcessingError(f"Line {line_number}: marks must be numeric.") from error
                if not 0 <= marks <= 100:
                    raise DataProcessingError(f"Line {line_number}: marks must be between 0 and 100.")
                records.append({"student_id": student_id, "name": name, "marks": marks})
            return records
    except FileNotFoundError as error:
        raise DataProcessingError(f"Input file not found: {path}") from error
    except PermissionError as error:
        raise DataProcessingError(f"Permission denied: {path}") from error


def filter_above(records: Iterable[dict[str, str | float]], threshold: float) -> list[dict[str, str | float]]:
    return [record for record in records if float(record["marks"]) >= threshold]


def sort_by_marks(records: Iterable[dict[str, str | float]], descending: bool = True) -> list[dict[str, str | float]]:
    return sorted(records, key=lambda record: float(record["marks"]), reverse=descending)


def summarize(records: Iterable[dict[str, str | float]]) -> dict[str, float | int | None]:
    marks = [float(record["marks"]) for record in records]
    return {
        "count": len(marks),
        "average": round(sum(marks) / len(marks), 2) if marks else None,
        "highest": max(marks) if marks else None,
        "lowest": min(marks) if marks else None,
    }


def export_records(records: Iterable[dict[str, str | float]], output_path: str | Path) -> Path:
    path = Path(output_path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=["student_id", "name", "marks"])
            writer.writeheader()
            for record in records:
                writer.writerow({**record, "marks": f"{float(record['marks']):.2f}"})
    except PermissionError as error:
        raise DataProcessingError(f"Permission denied: {path}") from error
    return path


def print_table(records: Iterable[dict[str, str | float]]) -> None:
    records = list(records)
    if not records:
        print("No records found.")
        return
    print("\nID       Name                 Marks")
    print("-" * 40)
    for record in records:
        print(f"{record['student_id']:<8} {record['name']:<20} {float(record['marks']):>5.2f}")


def run() -> None:
    input_path = input("Input CSV path: ").strip()
    try:
        records = read_records(input_path)
        print(f"Loaded {len(records)} record(s).")
        print_table(sort_by_marks(records))
        threshold = float(input("Minimum marks to export (0-100): ").strip())
        if not 0 <= threshold <= 100:
            raise DataProcessingError("Threshold must be between 0 and 100.")
        selected = filter_above(records, threshold)
        output_path = input("Output CSV path: ").strip()
        export_records(sort_by_marks(selected), output_path)
        summary = summarize(records)
        print(f"Exported {len(selected)} record(s) to {output_path}.")
        print(f"Average: {summary['average']} | Highest: {summary['highest']} | Lowest: {summary['lowest']}")
    except (DataProcessingError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    run()
