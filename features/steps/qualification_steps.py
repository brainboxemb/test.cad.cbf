"""Run a public CBF model and check both global and local geometry."""

import math
import time
from shutil import copyfile

from behave import given, then, when
from cbf.errors import CbfError

from qualification.geometry import inspect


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
