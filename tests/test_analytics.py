from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

import streamlit_app as app
from src.student_dashboard_analysis import load_table


class UploadedDatabase:
    def __init__(self, path: Path) -> None:
        self.name = "students.sqlite"
        self._data = path.read_bytes()

    def getvalue(self) -> bytes:
        return self._data


def create_quoted_table_database(path: Path) -> str:
    table_name = 'Student "Records"'
    quoted_name = '"' + table_name.replace('"', '""') + '"'
    with sqlite3.connect(path) as connection:
        connection.execute(f"CREATE TABLE {quoted_name} (student_name TEXT, score REAL)")
        connection.execute(
            f"INSERT INTO {quoted_name} (student_name, score) VALUES (?, ?)",
            ("Demo Student", 82.5),
        )
    return table_name


def test_standardize_frame_maps_common_student_columns() -> None:
    frame = pd.DataFrame(
        {
            "Name": ["Demo Student"],
            "Reg No": ["REG-001"],
            "Attendance": [88],
            "Marks": [76],
        }
    )

    result = app.standardize_frame(frame)

    assert result.loc[0, "student_name"] == "Demo Student"
    assert result.loc[0, "student_id"] == "REG-001"
    assert result.loc[0, "attendance_pct"] == 88
    assert result.loc[0, "average_score"] == 76


def test_risk_engine_assigns_explainable_levels() -> None:
    frame = pd.DataFrame(
        [
            {"student_id": "HIGH", "average_score": 45, "attendance_pct": 60},
            {"student_id": "MED", "average_score": 55, "attendance_pct": 70},
            {"student_id": "LOW", "average_score": 78, "attendance_pct": 92},
        ]
    )

    result = app.apply_risk(frame).set_index("student_id")

    assert result.loc["HIGH", "risk_level"] == "High"
    assert "low academic score" in result.loc["HIGH", "risk_reason"]
    assert result.loc["MED", "risk_level"] == "Medium"
    assert result.loc["LOW", "risk_level"] == "Low"
    assert result.loc["LOW", "risk_reason"] == "on track"


def test_uploaded_sqlite_uses_unique_temp_file_and_quotes_table_names(tmp_path: Path) -> None:
    database_path = tmp_path / "uploaded.sqlite"
    create_quoted_table_database(database_path)

    result = app.load_upload(UploadedDatabase(database_path))

    assert result.to_dict(orient="records") == [
        {"student_name": "Demo Student", "score": 82.5}
    ]


def test_analysis_loader_quotes_sqlite_table_names(tmp_path: Path) -> None:
    database_path = tmp_path / "source.sqlite"
    create_quoted_table_database(database_path)

    result = load_table(database_path)

    assert result.to_dict(orient="records") == [
        {"student_name": "Demo Student", "score": 82.5}
    ]
