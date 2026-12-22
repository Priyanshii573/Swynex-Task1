
import csv
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]


def validate_csv(file_path):
    path = Path(file_path)

    if not path.exists():
        print("FAIL: Input file does not exist.")
        return False

    try:
        with path.open("r", newline="", encoding="utf-8-sig") as file:

            sample = file.read(4096)
            file.seek(0)

            if not sample.strip():
                print("FAIL: Empty input file.")
                return False

            first_line = sample.splitlines()[0]
            delimiter = "\t" if "\t" in first_line else ","

            reader = csv.DictReader(file, delimiter=delimiter)

            if not reader.fieldnames:
                print("FAIL: Missing CSV header.")
                return False

            missing_columns = [
                field for field in REQUIRED_FIELDS
                if field not in reader.fieldnames
            ]

            if missing_columns:
                print("FAIL: Missing columns:", missing_columns)
                return False

            rows = list(reader)

            if not rows:
                print("FAIL: Input contains no records.")
                return False

            run_ids = set()

            for row_number, row in enumerate(rows, start=2):

                for field in REQUIRED_FIELDS:
                    if row[field] is None or not row[field].strip():
                        print(f"FAIL: Missing {field} at row {row_number}.")
                        return False

                run_id = row["run_id"]

                if run_id in run_ids:
                    print(f"FAIL: Duplicate run_id at row {row_number}.")
                    return False

                run_ids.add(run_id)

                try:
                    duration = int(row["duration_seconds"])
                except ValueError:
                    print(f"FAIL: Invalid duration at row {row_number}.")
                    return False

                if duration < 0:
                    print(f"FAIL: Negative duration at row {row_number}.")
                    return False

            print(f"PASS: Validated {len(rows)} records successfully.")
            return True

    except (OSError, csv.Error) as error:
        print(f"FAIL: Unable to read CSV: {error}")
        return False


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_csv.py <csv_file>")
        sys.exit(2)

    success = validate_csv(sys.argv[1])
    sys.exit(0 if success else 1)
