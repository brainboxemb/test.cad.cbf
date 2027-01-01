"""Start the selected CAD once, then build each model in a new design."""

import json
from dataclasses import asdict
import os
import time
from pathlib import Path

from cases import all_cases


def before_all(context):
    """Select one backend; CI runs the same scenarios in both backend jobs."""
    from cbf.backends import BACKENDS
    from cbf.forge import Forge

    context.cases = {case.id: case for case in all_cases()}
    context.cad = context.config.userdata.get("cad", "solidcraft")
    context.output = Path(os.environ.get("TEST_OUTPUT", "build/results")) / context.cad
    context.output.mkdir(parents=True, exist_ok=True)
    context.messages = []
    context.session_stats = {"session_starts": 0, "recovery_attempts": 0}
    context.session_started_at = time.monotonic()
    context.backend = BACKENDS[context.cad](on_message=context.messages.append)
    context.forge = Forge(context.backend)
    context.forge.__enter__()
    context.session_stats["session_starts"] += 1


def before_scenario(context, scenario):
    """Clear the log and create a fresh result for this scenario."""
    context.messages.clear()
    context.result = {}
    context.case = None


def after_scenario(context, scenario):
    """Keep the result and diagnostic log even when an assertion fails."""
    if context.case is None:
        return
    # Keep a compact excerpt of actual engine commands for the mirror controls.
    # Record the CAD response, not a reconstruction from the expected geometry.
    if context.case.id.startswith("through_patterns/mirrored-rows"):
        records = []
        for message in context.messages:
            if not message.builds:
                continue
            answer = message.answer if isinstance(message.answer, dict) else {}
            records.append({
                "name": message.name, "params": message.params,
                "error": message.error,
                "response": {key: answer[key] for key in ("applied", "failed_features", "error", "warning")
                             if key in answer},
            })
        context.result["native_commands"] = records
    # Retain native pattern evidence even if geometry or a parameter edit failed.
    if (context.case.feature_steps or context.case.id.startswith("feature_chains/")) and "feature_plan" not in context.result:
        from verification.feature_plan import feature_errors, pattern_targets

        patterns = pattern_targets(context.messages)
        context.result["feature_plan"] = {
            "expected": context.case.feature_steps,
            "patterns": patterns,
            "errors": feature_errors(patterns, context.case.feature_steps),
        }
    context.result["status"] = scenario.status.name
    context.result["case"] = context.case.id
    context.result["description"] = context.case.description
    context.result["origin"] = context.case.origin
    context.result["expected"] = {
        "volume": context.case.volume,
        "bounds": context.case.bounds,
        "solids": context.case.solids,
        "error": context.case.error,
        "parts": [asdict(part) for part in context.case.parts],
    }
    context.result["backend"] = context.cad
    context.result["assertions"] = [str(step.error_message) for step in scenario.steps if step.error_message]
    folder = context.output / context.case.id
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "commands.txt").write_text(
        "\n".join(str(message) for message in context.messages), encoding="utf-8"
    )
    # Record completion only after the diagnostic log has been saved.
    (folder / "result.json").write_text(json.dumps(context.result, indent=2), encoding="utf-8")


def after_all(context):
    """Close the CAD program even when some cases failed."""
    if hasattr(context, "forge"):
        completed = False
        try:
            context.forge.__exit__(None, None, None)
            completed = True
        finally:
            statistics = {
                **context.session_stats,
                "completed": completed,
                "seconds": round(time.monotonic() - context.session_started_at, 3),
            }
            (context.output / "session.json").write_text(json.dumps(statistics, indent=2), encoding="utf-8")
            print(f"{context.cad}: {statistics}")
