"""Tests for the synthetic alpha workflow demo."""

from __future__ import annotations

import math
import statistics
import tempfile
from pathlib import Path

from run_demo import (
    DEFAULT_FAMILIES,
    audit_library,
    effective_breadth,
    generate_synthetic_panel,
    max_off_diagonal,
    pearson_correlation,
    summarize_correlations,
    write_outputs,
)


def test_panel_shape_and_names() -> None:
    panel = generate_synthetic_panel(seed=123, days=50, members_per_family=3)
    expected_count = len(DEFAULT_FAMILIES) * 3

    assert len(panel["names"]) == expected_count
    assert len(panel["rows"]) == expected_count
    assert all(len(row) == 50 for row in panel["rows"])
    assert len(set(panel["names"])) == expected_count


def test_correlation_matrix_properties() -> None:
    panel = generate_synthetic_panel(seed=456, days=80, members_per_family=4)
    matrix = pearson_correlation(panel["rows"])
    n = len(matrix)
    assert n == len(panel["rows"])
    assert all(len(row) == n for row in matrix)
    for i in range(n):
        assert math.isclose(matrix[i][i], 1.0, abs_tol=1e-12)
        for j in range(n):
            assert math.isclose(matrix[i][j], matrix[j][i], abs_tol=1e-12)
            assert -1.0 <= matrix[i][j] <= 1.0


def test_redundancy_and_summary() -> None:
    panel = generate_synthetic_panel(seed=789, days=80, members_per_family=4)
    matrix = pearson_correlation(panel["rows"])
    redundancy = max_off_diagonal(matrix)
    assert len(redundancy) == len(panel["rows"])
    assert all(-1.0 <= value <= 1.0 for value in redundancy)

    summary = summarize_correlations(matrix, panel["families"])
    assert summary["total_pairs"] == len(panel["rows"]) * (len(panel["rows"]) - 1) // 2
    assert summary["within_family"] > summary["cross_family"]


def test_effective_breadth_positive() -> None:
    panel = generate_synthetic_panel(seed=101, days=100, members_per_family=4)
    matrix = pearson_correlation(panel["rows"])
    breadth = effective_breadth(matrix, panel["rows"])
    assert breadth["equal_volatility_approximation"] > 1.0
    assert breadth["realized_equal_weight"] > 1.0


def test_audit_and_output_generation() -> None:
    panel = generate_synthetic_panel(seed=202, days=60, members_per_family=2)
    audit = audit_library(panel)
    assert audit["reference_line"] == 0.7
    assert len(audit["highest_pairs"]) <= 10
    assert all(
        item["current_redundancy"] > 0.7
        for item in audit["flagged_above_reference_line"]
    )

    with tempfile.TemporaryDirectory() as temporary_directory:
        temporary_path = Path(temporary_directory)
        outputs = write_outputs(
            audit,
            panel["seed"],
            panel["days"],
            output_dir=temporary_path,
        )
        assert all(Path(path).exists() for path in outputs.values())

        report_text = Path(outputs["report"]).read_text(encoding="utf-8")
        assert "Synthetic Alpha Library Redundancy Report" in report_text
        assert "Equal-volatility approximation" in report_text


if __name__ == "__main__":
    test_panel_shape_and_names()
    test_correlation_matrix_properties()
    test_redundancy_and_summary()
    test_effective_breadth_positive()
    test_audit_and_output_generation()
    print("all tests passed")
