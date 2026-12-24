
import csv
from pathlib import Path

from scripts.validate_csv import validate_csv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PRACTICE_DATA = (
    PROJECT_ROOT / "data" / "original" / "practice-data.csv"
)


def create_csv(file_path, headers, rows):
    """Create a synthetic CSV file for testing."""
    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


def test_original_practice_data_is_valid():
    """The supplied practice data should pass validation."""
    assert validate_csv(PRACTICE_DATA) is True


def test_empty_file_is_rejected(tmp_path):
    """An empty input file should fail validation."""
    file_path = tmp_path / "empty.csv"
    file_path.write_text("", encoding="utf-8")

    assert validate_csv(file_path) is False


def test_negative_duration_is_rejected(tmp_path):
    """Negative duration values should fail validation."""
    file_path = tmp_path / "negative_duration.csv"

    create_csv(
        file_path,
        ["run_id", "stage", "status", "duration_seconds", "version"],
        [["RUN-001", "processing", "pending", -10, "Version 1"]],
    )

    assert validate_csv(file_path) is False


def test_duplicate_run_id_is_rejected(tmp_path):
    """Duplicate run IDs should fail validation."""
    file_path = tmp_path / "duplicate_run_id.csv"

    create_csv(
        file_path,
        ["run_id", "stage", "status", "duration_seconds", "version"],
        [
            ["RUN-001", "processing", "pending", 10, "Version 1"],
            ["RUN-001", "shipped", "closed", 20, "Version 2"],
        ],
    )

    assert validate_csv(file_path) is False


def test_missing_required_column_is_rejected(tmp_path):
    """Missing required columns should fail validation."""
    file_path = tmp_path / "missing_column.csv"

    create_csv(
        file_path,
        ["run_id", "stage", "status", "duration_seconds"],
        [["RUN-001", "processing", "pending", 10]],
    )

    assert validate_csv(file_path) is False
