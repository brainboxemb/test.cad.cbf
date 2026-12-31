"""Measure the live CAD design and compare it with independent expectations."""

import math


def native_measure(forge):
    """Measure all solids together, including the total outer bounds."""
    solids = forge.measure()
    return {
        "solids": len(solids),
        "parts": [{"volume":s.volume,"bounds":[s.minimum,s.maximum]} for s in solids],
        "volume": sum(s.volume for s in solids),
        "bounds": [
            [min(s.minimum[i] for s in solids) for i in range(3)],
            [max(s.maximum[i] for s in solids) for i in range(3)],
        ] if solids else None,
    }


def geometry_errors(expected, result):
    """Keep native and STEP volume errors distinct; check native bounds and count."""
    measured = result["measured"]
    errors = []
    for name, value in (("native volume", measured["volume"]), ("STEP volume", result["step_volume"])):
        if not math.isclose(value, expected.volume, rel_tol=0, abs_tol=expected.tolerance):
            errors.append(f"{name}: {value:.6f}, expected {expected.volume:.6f}")
    if measured["bounds"] is None or any(
        abs(a-e)>1e-4 for actual, wanted in zip(measured["bounds"],expected.bounds,strict=True)
        for a,e in zip(actual,wanted,strict=True)
    ):
        errors.append(f"bounds: {measured['bounds']}, expected {expected.bounds}")
    if expected.solids is not None and measured["solids"] != expected.solids:
        errors.append(f"solid count: {measured['solids']}, expected {expected.solids}")
    if getattr(expected,"cylindrical_walls",()):
        if "cylindrical_walls" not in result:
            errors.append("Missing cylindrical wall measurements")
        else:
            errors.extend(result["wall_errors"])
    if expected.parts:
        from verification.assembly import assembly_errors

        errors.extend(assembly_errors(expected,result))
    if expected.solids is not None and result["step_solids"] != expected.solids:
        errors.append(f"STEP solid count: {result['step_solids']}, expected {expected.solids}")
    return errors


def wrong_points(result):
    """Return all probes where the exported STEP differs from the expected material."""
    return [point for point in result["points"] if point["actual"] != point["expected"]]
