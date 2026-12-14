"""Analyse Toronto Job Bank postings."""
import argparse
from pathlib import Path

from .benchmarks import DEFAULT_BENCHMARKS
from .labour import (
    commute_tax,
    fetch_month,
    in_city,
    minimum_wage_bunching,
    month_label,
    summarize,
)
from .labour import (
    load_postings as load_jobbank,
)
from .labour_report import COMMUTE_MINUTES, SHIFT_HOURS, write_labour_outputs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    labour = sub.add_parser("labour", help="Toronto labour market from Job Bank open data (about 50 MB per month)")
    labour.add_argument("--months", nargs="+", default=["2026-09", "2026-10"],
                        help="months to analyse as YYYY-MM; the last one is the main month")
    labour.add_argument("--data-dir", default="data/jobbank")
    labour.add_argument("--files", nargs="+", help="local monthly CSVs named YYYY-MM.csv instead of downloading")
    labour.add_argument("--out", default="output")
    args = parser.parse_args(argv)
    paths = [Path(f) for f in args.files] if args.files else [
        fetch_month(int(m[:4]), int(m[5:7]), args.data_dir) for m in args.months]
    run_labour(paths, Path(args.out))
    return 0


SOURCE_NOTE = ("Source: Employment and Social Development Canada, \"Job Postings Advertised on Canada's National "
               "Job Bank Website\" (open.canada.ca). Contains information licensed under the Open Government "
               "Licence – Canada.")


def run_labour(paths: list[Path], out: Path) -> None:
    months = [(month_label(p), in_city(load_jobbank(p))) for p in sorted(paths)]
    latest_label, latest_rows = months[-1]
    summary = summarize(latest_rows, DEFAULT_BENCHMARKS, latest_label)
    bunching = [minimum_wage_bunching(rows, label) for label, rows in months]
    base = summary.entry_level_median or summary.median or 0.0
    grid = commute_tax(base, SHIFT_HOURS, COMMUTE_MINUTES)
    title = f"Toronto labour market – Job Bank postings first published in {latest_label}"
    paths_out = write_labour_outputs(summary, bunching, grid, DEFAULT_BENCHMARKS, out, title, SOURCE_NOTE)
    print(paths_out["labour.md"].read_text(encoding="utf-8"))
