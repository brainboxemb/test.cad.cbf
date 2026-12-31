"""Inspect the actual pattern commands sent to each CAD program."""


def pattern_targets(messages):
    """Return each native solid pattern and the feature/body IDs it actually received."""
    patterns = []
    for message in messages:
        params = message.params
        definition = params.get("def", {})
        if message.name.startswith("solid.pattern."):
            kind = message.name
            features, bodies = params.get("features", []), params.get("bodies", [])
        elif message.name == "add_feature" and definition.get("type") in (
            "rectangular_pattern", "circular_pattern"
        ):
            kind = definition["type"]
            objects = definition.get("objects", {})
            features, bodies = objects.get("features", []), objects.get("bodies", [])
        else:
            continue
        patterns.append({"command": kind, "features": features, "bodies": bodies})
    return patterns


def feature_errors(patterns, expected):
    """Compare explicit feature reference counts; None means any nonempty feature list."""
    if not expected:
        return []
    if len(patterns) != len(expected):
        return [f"Native pattern count: {len(patterns)}, expected {len(expected)}"]
    errors = []
    for index,(pattern,count) in enumerate(zip(patterns,expected,strict=True),1):
        ids = pattern["features"]
        if not ids or pattern["bodies"] or (count is not None and len(ids)!=count):
            errors.append(f"Pattern {index}: {pattern}; expected {count or 'one or more'} feature references")
        elif len(set(ids)) != len(ids):
            errors.append(f"Pattern {index}: duplicate feature IDs: {ids}")
    return errors
