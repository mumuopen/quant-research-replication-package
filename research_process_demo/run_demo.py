"""Synthetic alpha library workflow demo.

Generates a deterministic synthetic signal library, audits its correlation
structure, and writes reproducible outputs. Standard library only.
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"
DEFAULT_SEED = 20261229
DEFAULT_DAYS = 500
DEFAULT_FAMILIES = [
    "F1_price_reversal",
    "F2_overnight_intraday",
    "F3_option_skew",
    "F4_liquidity",
    "F5_fundamental_items",
]
DEFAULT_MEMBERS_PER_FAMILY = 4
REFERENCE_LINE = 0.7


def generate_synthetic_panel(
    seed: int = DEFAULT_SEED,
    days: int = DEFAULT_DAYS,
    families: list[str] | None = None,
    members_per_family: int = DEFAULT_MEMBERS_PER_FAMILY,
) -> dict:
    """Generate a synthetic alpha panel with family structure."""
    if days < 10:
        raise ValueError("days must be at least 10")
    if members_per_family < 1:
        raise ValueError("members_per_family must be positive")

    family_names = families or DEFAULT_FAMILIES
    rng = random.Random(seed)
    family_factor_rng = random.Random(seed + 1)
    member_rng = random.Random(seed + 2)

    family_factors = {
        family: [family_factor_rng.gauss(0.0, 1.0) for _ in range(days)]
        for family in family_names
    }

    names: list[str] = []
    signal_families: list[str] = []
    rows: list[list[float]] = []
    family_loading = 0.8
    idiosyncratic_sd = 0.6

    for family in family_names:
        for member_index in range(1, members_per_family + 1):
            name = f"{family}_M{member_index}"
            names.append(name)
            signal_families.append(family)
            rows.append(
                [
                    family_loading * value + member_rng.gauss(0.0, idiosyncratic_sd)
                    for value in family_factors[family]
                ]
            )

    return {
        "seed": seed,
        "days": days,
        "names": names,
        "families": signal_families,
        "rows": rows,
    }


def pearson_correlation(rows: list[list[float]]) -> list[list[float]]:
    """Compute a full Pearson correlation matrix."""
    count = len(rows)
    if count == 0:
        return []
    if any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("all rows must have equal length")

    means = [statistics.fmean(row) for row in rows]
    centered = [[value - mean for value in row] for row, mean in zip(rows, means)]
    squared_sums = [sum(value * value for value in row) for row in centered]

    matrix: list[list[float]] = []
    for i in range(count):
        current: list[float] = []
        for j in range(count):
            if i == j:
                current.append(1.0)
                continue
            denominator = math.sqrt(squared_sums[i] * squared_sums[j])
            if denominator == 0.0:
                current.append(0.0)
                continue
            numerator = sum(a * b for a, b in zip(centered[i], centered[j]))
            current.append(numerator / denominator)
        matrix.append(current)
    return matrix


def max_off_diagonal(matrix: list[list[float]]) -> list[float]:
    """Return the maximum off-diagonal correlation for each row."""
    if not matrix:
        return []
    result: list[float] = []
    for i, row in enumerate(matrix):
        candidates = [value for j, value in enumerate(row) if j != i]
        result.append(max(candidates) if candidates else 0.0)
    return result


def summarize_correlations(
    matrix: list[list[float]],
    families: list[str],
) -> dict:
    """Summarize pairwise correlations within and across families."""
    n = len(matrix)
    within: list[float] = []
    across: list[float] = []
    all_pairs: list[float] = []

    for i in range(n):
        for j in range(i + 1, n):
            value = matrix[i][j]
            all_pairs.append(value)
            if families[i] == families[j]:
                within.append(value)
            else:
                across.append(value)

    return {
        "mean_pairwise": statistics.fmean(all_pairs) if all_pairs else 0.0,
        "within_family": statistics.fmean(within) if within else 0.0,
        "cross_family": statistics.fmean(across) if across else 0.0,
        "negative_pairs": sum(value < 0 for value in all_pairs),
        "pairs_below_0_10": sum(value < 0.10 for value in all_pairs),
        "total_pairs": len(all_pairs),
    }


def effective_breadth(matrix: list[list[float]], rows: list[list[float]]) -> dict:
    """Compute effective breadth both by approximation and realized variance."""
    n = len(rows)
    if n == 0:
        return {
            "equal_volatility_approximation": 0.0,
            "realized_equal_weight": 0.0,
        }

    mean_pairwise = summarize_correlations(matrix, [""] * n)["mean_pairwise"]
    approximation = n / (1.0 + (n - 1) * mean_pairwise) if n > 1 else 1.0

    variances = [statistics.variance(row) for row in rows]
    mean_variance = statistics.fmean(variances)
    days = len(rows[0])
    portfolio_returns = [0.0] * days
    for row in rows:
        for t, value in enumerate(row):
            portfolio_returns[t] += value / n
    portfolio_variance = statistics.variance(portfolio_returns)
    realized = mean_variance / portfolio_variance if portfolio_variance > 0 else 0.0

    return {
        "equal_volatility_approximation": approximation,
        "realized_equal_weight": realized,
    }


def audit_library(panel: dict, reference_line: float = REFERENCE_LINE) -> dict:
    """Run the full synthetic-library audit."""
    matrix = pearson_correlation(panel["rows"])
    current_redundancy = max_off_diagonal(matrix)
    correlation_summary = summarize_correlations(matrix, panel["families"])
    breadth = effective_breadth(matrix, panel["rows"])

    flagged = [
        {
            "name": panel["names"][index],
            "family": panel["families"][index],
            "current_redundancy": current_redundancy[index],
        }
        for index, value in enumerate(current_redundancy)
        if value > reference_line
    ]

    highest_pairs = []
    for i in range(len(matrix)):
        for j in range(i + 1, len(matrix)):
            highest_pairs.append(
                {
                    "signal_a": panel["names"][i],
                    "signal_b": panel["names"][j],
                    "same_family": panel["families"][i] == panel["families"][j],
                    "correlation": matrix[i][j],
                }
            )
    highest_pairs.sort(key=lambda item: item["correlation"], reverse=True)

    return {
        "names": panel["names"],
        "families": panel["families"],
        "rows": panel["rows"],
        "matrix": matrix,
        "current_redundancy": current_redundancy,
        "correlation_summary": correlation_summary,
        "effective_breadth": breadth,
        "flagged_above_reference_line": flagged,
        "highest_pairs": highest_pairs[:10],
        "reference_line": reference_line,
    }


def write_outputs(
    audit: dict,
    seed: int,
    days: int,
    output_dir: Path | None = None,
) -> dict:
    """Write CSV, Markdown, and JSON outputs."""
    target_dir = output_dir or OUTPUT_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    names = audit["names"]
    rows = audit["rows"]
    matrix = audit["matrix"]

    panel_path = target_dir / "alpha_panel.csv"
    with panel_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["day", *names])
        for day_index in range(days):
            writer.writerow([day_index + 1, *[row[day_index] for row in rows]])

    matrix_path = target_dir / "correlation_matrix.csv"
    with matrix_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["signal", *names])
        for name, row in zip(names, matrix):
            writer.writerow([name, *[f"{value:.6f}" for value in row]])

    summary = {
        "seed": seed,
        "days": days,
        "signal_count": len(names),
        "correlation_summary": audit["correlation_summary"],
        "effective_breadth": audit["effective_breadth"],
        "reference_line": audit["reference_line"],
        "flagged_above_reference_line": audit["flagged_above_reference_line"],
        "highest_pairs": audit["highest_pairs"],
    }
    summary_path = target_dir / "summary.json"
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    flagged_lines = [
        f"- `{item['name']}` ({item['family']}): {item['current_redundancy']:.3f}"
        for item in audit["flagged_above_reference_line"]
    ] or ["- None"]

    pair_lines = [
        f"- `{item['signal_a']}` vs `{item['signal_b']}`: {item['correlation']:.3f} "
        f"({'same family' if item['same_family'] else 'cross-family'})"
        for item in audit["highest_pairs"]
    ]

    report = [
        "# Synthetic Alpha Library Redundancy Report",
        "",
        "## Scope",
        "",
        f"- Synthetic seed: `{seed}`",
        f"- Days: `{days}`",
        f"- Signals: `{len(names)}`",
        f"- Reference line: `{audit['reference_line']}`",
        "",
        "## Correlation Summary",
        "",
        f"- Mean pairwise correlation: **{audit['correlation_summary']['mean_pairwise']:.3f}**",
        f"- Within-family mean: **{audit['correlation_summary']['within_family']:.3f}**",
        f"- Cross-family mean: **{audit['correlation_summary']['cross_family']:.3f}**",
        f"- Pairs below 0.10: **{audit['correlation_summary']['pairs_below_0_10']} / {audit['correlation_summary']['total_pairs']}**",
        f"- Negative pairs: **{audit['correlation_summary']['negative_pairs']}**",
        "",
        "## Effective Breadth",
        "",
        f"- Equal-volatility approximation: **{audit['effective_breadth']['equal_volatility_approximation']:.3f}**",
        f"- Realized equal-weight breadth: **{audit['effective_breadth']['realized_equal_weight']:.3f}**",
        "",
        "The equal-volatility figure is a portfolio-width proxy, not a count of independent signals.",
        "",
        "## Signals Above Reference Line",
        "",
        *flagged_lines,
        "",
        "## Highest Correlation Pairs",
        "",
        *pair_lines,
        "",
        "## Boundary",
        "",
        "This report uses synthetic data only. It demonstrates process discipline and reproducibility, not profitability or live performance.",
        "",
    ]
    report_path = target_dir / "redundancy_report.md"
    report_path.write_text("\n".join(report), encoding="utf-8")

    return {
        "alpha_panel": panel_path,
        "correlation_matrix": matrix_path,
        "summary": summary_path,
        "report": report_path,
    }


def main() -> None:
    panel = generate_synthetic_panel()
    audit = audit_library(panel)
    outputs = write_outputs(audit, panel["seed"], panel["days"])
    print(
        json.dumps(
            {
                "signal_count": len(audit["names"]),
                "mean_pairwise": round(audit["correlation_summary"]["mean_pairwise"], 3),
                "within_family": round(audit["correlation_summary"]["within_family"], 3),
                "cross_family": round(audit["correlation_summary"]["cross_family"], 3),
                "equal_volatility_breadth": round(
                    audit["effective_breadth"]["equal_volatility_approximation"], 3
                ),
                "realized_equal_weight_breadth": round(
                    audit["effective_breadth"]["realized_equal_weight"], 3
                ),
                "flagged_above_reference_line": len(audit["flagged_above_reference_line"]),
                "outputs": {key: str(value) for key, value in outputs.items()},
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
