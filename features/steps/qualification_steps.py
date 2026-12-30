"""Run a public CBF model and check both global and local geometry."""

import math
import time
from dataclasses import asdict
from shutil import copyfile

from behave import given, then, when
from cbf.errors import CbfError

from qualification.geometry import inspect
from qualification.native_edits import change
from qualification.history import native_history


@given('qualification case "{case_id}"')
def select_case(context, case_id):
    """Select the checked-in model and copy its unchanged source to the results."""
    context.case = context.cases[case_id]
    context.folder = context.output / case_id
    context.folder.mkdir(parents=True, exist_ok=True)
    context.model_file = context.case.model_path
    copyfile(context.model_file, context.folder / "model.py")


@when("the model is built by the selected CAD backend")
def build(context):
    """Build, measure and export without replay; record a failure separately."""
    start = time.monotonic()
    stage = "build"
    try:
        context.forge.build(context.forge.load_model(context.model_file))
        stage = "measure"
        solids = context.forge.measure()
        context.result["measured"] = {
            "solids": len(solids),
            "volume": sum(s.volume for s in solids),
            "bounds": [
                [min(s.minimum[i] for s in solids) for i in range(3)],
                [max(s.maximum[i] for s in solids) for i in range(3)],
            ] if solids else None,
        }
        stage = "export"
        path = context.folder / "model.step"
        context.forge.save(path)
        stage = "independent STEP validation"
        context.result.update(inspect(path, context.case.probes))
        try:
            (context.folder / "picture.png").write_bytes(context.forge.picture())
        except Exception as error:
            context.result["picture_problem"] = str(error)
    except Exception as error:
        context.result.update(
            problem=str(error), exception=type(error).__name__, stage=stage,
            cbf_error=isinstance(error, CbfError),
        )
        # A model refusal does not require restarting CAD. Clear the design;
        # only reopen the program if that reset itself fails.
        try:
            context.backend.clear()
        except Exception as reset_error:
            context.result["reset_problem"] = str(reset_error)
            context.recovery_attempts += 1
            try:
                context.forge.__exit__(None, None, None)
                context.forge.__enter__()
                context.session_starts += 1
            except Exception as restart_error:
                context.result["restart_problem"] = str(restart_error)
    finally:
        context.result["seconds"] = round(time.monotonic()-start, 3)


@then("the build must have the expected outcome")
def outcome(context):
    """Only a CBF build refusal containing the expected reason counts as a pass."""
    case, result = context.case, context.result
    if case.error:
        assert result.get("stage") == "build" and result.get("cbf_error"), result
        assert case.error.lower() in result.get("problem", "").lower(), result
    else:
        assert not result.get("problem"), result


@then("successful geometry must match the independent volume and bounds")
def geometry(context):
    """Check native measurements and independent STEP volume."""
    case, result = context.case, context.result
    if case.error:
        return
    measured = result["measured"]
    checks = [
        ("native volume", measured["volume"], case.volume),
        ("STEP volume", result["step_volume"], case.volume),
    ]
    for name, actual, expected in checks:
        assert math.isclose(actual, expected, rel_tol=0, abs_tol=case.tolerance), (
            f"{name}: {actual}, expected {expected}"
        )
    for actual, expected in zip(measured["bounds"], case.bounds, strict=True):
        assert all(abs(a-e) < 1e-4 for a,e in zip(actual, expected, strict=True)), (
            f"bounds {measured['bounds']}, expected {case.bounds}"
        )
    if case.solids is not None:
        assert measured["solids"] == case.solids, measured


@then("every specified local material probe must match")
def points(context):
    """Distinguish correct edge selection from equal-volume wrong selections."""
    if context.case.error:
        return
    bad = [p for p in context.result["points"] if p["actual"] != p["expected"]]
    assert not bad, f"Wrong material at {bad}"


@then("every native parameter edit must preserve the expected geometry")
def native_edits(context):
    """Measure and export each state in the original CAD design, even after a mismatch."""
    results = []
    context.result["edits"] = results
    failures = []
    for number, edit in enumerate(context.case.edits, 1):
        row = {"expected": asdict(edit)}
        results.append(row)
        try:
            change(context.backend, context.cad, edit.name, edit.value, edit.operation)
            solids = context.forge.measure()
            measured = {
                "solids": len(solids),
                "volume": sum(s.volume for s in solids),
                "bounds": [
                    [min(s.minimum[i] for s in solids) for i in range(3)],
                    [max(s.maximum[i] for s in solids) for i in range(3)],
                ] if solids else None,
            }
            row["measured"] = measured
            path = context.folder / f"edit-{number:02}.step"
            context.forge.save(path)
            row.update(inspect(path, edit.probes))
            errors = []
            for name, value in (("native volume", measured["volume"]), ("STEP volume", row["step_volume"])):
                if not math.isclose(value, edit.volume, rel_tol=0, abs_tol=edit.tolerance):
                    errors.append(f"{name}: {value:.6f}, expected {edit.volume:.6f}")
            if measured["solids"] != edit.solids:
                errors.append(f"solid count: {measured['solids']}, expected {edit.solids}")
            if measured["bounds"] is None or any(
                abs(a-e)>1e-4 for actual, expected in zip(measured["bounds"],edit.bounds,strict=True)
                for a,e in zip(actual,expected,strict=True)
            ):
                errors.append(f"bounds: {measured['bounds']}, expected {edit.bounds}")
            wrong = [p for p in row["points"] if p["actual"] != p["expected"]]
            if wrong:
                errors.append(f"{len(wrong)} incorrect local material probes")
            row["errors"] = errors
            try:
                (context.folder / f"edit-{number:02}.png").write_bytes(context.forge.picture())
            except Exception as error:
                row["picture_problem"] = str(error)
        except Exception as error:
            row["errors"] = [f"{type(error).__name__}: {error}"]
        if row["errors"]:
            failures.append(f"{edit.name}={edit.value}: {'; '.join(row['errors'])}")
    assert not failures, "\n".join(failures)


@then("inspect the proposed native CAD history")
def inspect_history(context):
    """Record the native command-plan choice without making an unapproved proposal a test failure."""
    model = context.forge.load_model(context.model_file)
    commands = context.backend.translate(model)
    context.result["history"] = native_history(commands, context.cad, context.case.history)
