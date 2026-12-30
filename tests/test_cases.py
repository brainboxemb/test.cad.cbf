"""The scenario index and the Python case definitions must agree."""

import ast
from pathlib import Path

from behave.parser import parse_file

from cases import all_cases
from qualification.report import generate


def test_every_case_has_one_behave_scenario():
    ids = []
    for path in Path("features").glob("*.feature"):
        feature = parse_file(str(path))
        for scenario in feature.scenarios:
            for examples in scenario.examples:
                ids.extend(row["case"] for row in examples.table.rows)
    expected = [case.id for case in all_cases()]
    assert sorted(ids) == sorted(expected)


def test_models_are_valid_python_and_expectations_are_complete():
    for case in all_cases():
        ast.parse(case.source)
        if case.error:
            assert case.volume is None
        else:
            assert case.volume > 0 and case.bounds and case.probes
            assert len({point for point, _ in case.probes}) == len(case.probes)


def test_report_marks_missing_results(tmp_path):
    generate(tmp_path / "results", tmp_path / "output", "test", "")
    report = (tmp_path / "output" / "README.md").read_text()
    assert f"| solidcraft | 0 | 0 | {len(all_cases())} |" in report
    assert (tmp_path / "output" / "index.html").is_file()
