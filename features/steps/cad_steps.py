"""Run a public CBF model and check both global and local geometry."""

import time
import traceback
from dataclasses import asdict
from shutil import copyfile

from behave import given, then, when
from cbf.errors import CbfError

from verification.geometry import inspect
from verification.measure import geometry_errors, native_measure, wrong_points
from verification.native_edits import change
from verification.history import native_history


@given('test case "{case_id}"')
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
        context.result["measured"] = native_measure(context.forge)
        stage = "export"
        path = context.folder / "model.step"
        context.forge.save(path)
        stage = "independent STEP validation"
        context.result.update(inspect(path, context.case.probes, assembly=bool(context.case.parts),
                                      cylindrical_walls=context.case.cylindrical_walls))
        try:
            (context.folder / "picture.png").write_bytes(context.forge.picture())
        except Exception as error:
            context.result["picture_problem"] = str(error)
    except Exception as error:
        context.result.update(
            problem=str(error), exception=type(error).__name__, stage=stage,
            cbf_error=isinstance(error, CbfError),
            traceback=traceback.format_exc() if not isinstance(error, CbfError) else None,
        )
        # A model refusal does not require restarting CAD. Clear the design;
        # only reopen the program if that reset itself fails.
        try:
            context.backend.clear()
        except Exception as reset_error:
            context.result["reset_problem"] = str(reset_error)
            context.session_stats["recovery_attempts"] += 1
            try:
                context.forge.__exit__(None, None, None)
                context.forge.__enter__()
                context.session_stats["session_starts"] += 1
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
    errors = geometry_errors(case, result)
    assert not errors, "\n".join(errors)


@then("every specified local material probe must match")
def points(context):
    """Distinguish correct edge selection from equal-volume wrong selections."""
    if context.case.error:
        return
    bad = wrong_points(context.result)
    assert not bad, f"Wrong material at {bad}"


@then("the initial geometry and every native edit must match the independent expectations")
def native_edits(context):
    """Measure and export each state in the original CAD design, even after a mismatch."""
    results = []
    context.result["edits"] = results
    initial = geometry_errors(context.case, context.result)
    wrong = wrong_points(context.result)
    if wrong:
        initial.append(f"{len(wrong)} incorrect local material probes: {wrong}")
    context.result["initial_errors"] = initial
    failures = ["as built: "+"; ".join(initial)] if initial else []
    for number, edit in enumerate(context.case.edits, 1):
        row = {"expected": asdict(edit)}
        results.append(row)
        try:
            change(context.backend, context.cad, edit.name, edit.value, edit.operation)
            row["measured"] = native_measure(context.forge)
            path = context.folder / f"edit-{number:02}.step"
            context.forge.save(path)
            row.update(inspect(path, edit.probes, assembly=bool(edit.parts)))
            errors = geometry_errors(edit, row)
            wrong = wrong_points(row)
            if wrong:
                errors.append(f"{len(wrong)} incorrect local material probes: {wrong}")
            row["errors"] = errors
            try:
                (context.folder / f"edit-{number:02}.png").write_bytes(context.forge.picture())
            except Exception as error:
                row["picture_problem"] = str(error)
        except Exception as error:
            row["errors"] = [f"{type(error).__name__}: {error}"]
        if row["errors"]:
            failures.append(f"{edit.name}={edit.value}: {'; '.join(row['errors'])}")
    if failures:
        context.result.update(stage="native_edit_validation", exception="GeometryMismatch",
                              problem="\n".join(failures))
    assert not failures, "\n".join(failures)


@then("inspect the proposed native CAD history")
def inspect_history(context):
    """Record the native command-plan choice without making an unapproved proposal a test failure."""
    model = context.forge.load_model(context.model_file)
    commands = context.backend.translate(model)
    context.result["history"] = native_history(commands, context.cad, context.case.history)


@then("the native pattern must repeat the specified features")
def verify_feature_plan(context):
    """Check actual transmitted feature targets, not a second translation of the model."""
    from verification.feature_plan import feature_errors, pattern_targets

    patterns = pattern_targets(context.messages)
    errors = feature_errors(patterns, context.case.feature_steps)
    context.result["feature_plan"] = {
        "expected": context.case.feature_steps,
        "patterns": patterns,
        "errors": errors,
    }
    if errors:
        context.result.update(stage="feature_plan",exception="NativeFeatureMismatch",
                              problem="\n".join(errors))
    assert not errors, "\n".join(errors)


@then("the fixed native document must survive save and reopen")
@then("the nominal and edited assembly must survive native save and reopen")
@then("the original nominal document and edited diameters must survive native save and reopen")
def verify_native_persistence(context):
    """Reopen nominal and edited files and check both geometry and native editability."""
    from verification.native_persistence import reopen

    failures = []
    records = []
    context.result["persistence"] = records

    def checkpoint(label, expected):
        row = {"state": label}
        records.append(row)
        try:
            path = context.folder / (label + context.backend.design_ending)
            reopen(context.backend, context.forge, context.cad, path)
            row["file"] = path.name
            row["bytes"] = path.stat().st_size
            row["measured"] = native_measure(context.forge)
            step_path = context.folder / (label + ".step")
            context.forge.save(step_path)
            row.update(inspect(step_path, expected.probes, assembly=bool(expected.parts),
                               cylindrical_walls=getattr(expected,"cylindrical_walls",())))
            row["errors"] = geometry_errors(expected, row)
            if context.case.native_assembly:
                from verification.native_structure import read_native, structure_errors, identity_errors

                row["native_structure"] = read_native(path, context.cad)
                edits = () if label == "nominal-reopened" else context.case.edits
                row["errors"].extend(structure_errors(
                    row["native_structure"], context.case.native_assembly, edits))
                if edits and records[0].get("native_structure"):
                    row["errors"].extend(identity_errors(
                        records[0]["native_structure"], row["native_structure"]))
            wrong = wrong_points(row)
            if wrong:
                row["errors"].append(f"Wrong material: {wrong}")
        except Exception as error:
            row["errors"] = [f"{type(error).__name__}: {error}"]
        failures.extend(f"{label}: {error}" for error in row["errors"])

    checkpoint("nominal-reopened", context.case)
    # Do not edit an empty or wrong document after an unsuccessful reopen.
    if "measured" not in records[-1] or "step_volume" not in records[-1]:
        context.result.update(stage="native_persistence", exception="ReopenFailed",
                              problem="\n".join(failures))
        assert not failures, "\n".join(failures)
    if context.case.edits:
        try:
            native_edits(context)
        except AssertionError as error:
            failures.append(str(error))
        checkpoint("edited-reopened", context.case.edits[-1])
    if failures:
        context.result.update(stage="native_persistence", exception="PersistenceMismatch",
                              problem="\n".join(failures))
    assert not failures, "\n".join(failures)
