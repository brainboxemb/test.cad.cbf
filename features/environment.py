"""Start the selected CAD once, then build each model in a new design."""

import json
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
    context.output = Path(os.environ.get("QUALIFICATION_OUTPUT", "build/results")) / context.cad
    context.output.mkdir(parents=True, exist_ok=True)
    context.messages = []
    context.session_starts = 0
    context.recovery_attempts = 0
    context.session_started_at = time.monotonic()
    context.backend = BACKENDS[context.cad](on_message=context.messages.append)
    context.forge = Forge(context.backend)
    context.forge.__enter__()
    context.session_starts += 1


def before_scenario(context, scenario):
    """Clear the log and create a fresh result for this scenario."""
    context.messages.clear()
    context.result = {}
    context.case = None


def after_scenario(context, scenario):
    """Keep the result and diagnostic log even when an assertion fails."""
    if context.case is None:
        return
    context.result["status"] = scenario.status.name
    context.result["case"] = context.case.id
    context.result["description"] = context.case.description
    context.result["origin"] = context.case.origin
    context.result["expected"] = {
        "volume": context.case.volume,
        "bounds": context.case.bounds,
        "solids": context.case.solids,
        "error": context.case.error,
    }
    context.result["backend"] = context.cad
    context.result["assertions"] = [str(step.error_message) for step in scenario.steps if step.error_message]
    folder = context.output / context.case.id
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "result.json").write_text(json.dumps(context.result, indent=2), encoding="utf-8")
    (folder / "commands.txt").write_text(
        "\n".join(str(message) for message in context.messages), encoding="utf-8"
    )


def after_all(context):
    """Close the CAD program even when some cases failed."""
    if hasattr(context, "forge"):
        try:
            context.forge.__exit__(None, None, None)
        finally:
            statistics = {
                "session_starts": context.session_starts,
                "recovery_attempts": context.recovery_attempts,
                "seconds": round(time.monotonic() - context.session_started_at, 3),
            }
            (context.output / "session.json").write_text(json.dumps(statistics, indent=2), encoding="utf-8")
            print(f"{context.cad}: {statistics}")
