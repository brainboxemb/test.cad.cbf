"""Inspect the translated command plan separately from geometric qualification.

These observations test proposals in upstream issues #57, #60 and #82.
They are not assertions about approved design requirements or the native timeline.
"""


def native_history(commands, cad, target):
    """Identify native rectangle, feature-pattern, mirror and cut commands."""
    evidence = []
    matches = []
    for command in commands:
        name, params = command.name, command.params
        definition = params.get("def", {})
        if not isinstance(definition, dict):
            definition = {}
        kind = definition.get("type", name)
        objects = definition.get("objects", {})
        if not isinstance(objects, dict):
            objects = {}
        feature_target = bool(params.get("features") or objects.get("type") == "features"
                              or definition.get("features"))
        if any(word in kind for word in ("rectangle", "fillet", "pattern", "mirror", "combine", "cylinder", "extrude")):
            evidence.append({"command": name, "type": kind, "targets_features": feature_target,
                             "params": params})
        if target == "rounded_rectangle" and name == "sketch.rectangle.rounded":
            matches.append(name)
        elif target == "feature_pattern" and "pattern" in kind and feature_target:
            matches.append(kind)
        elif target == "feature_mirror" and "mirror" in kind and feature_target:
            matches.append(kind)
        elif target == "direct_cuts" and kind != "combine" and (
                params.get("operation") == "cut" or definition.get("operation") == "cut"):
            matches.append(kind)
    applicable = not (target == "rounded_rectangle" and cad != "solidcraft")
    expected = 3 if target == "direct_cuts" else 1
    return {"target": target, "status": "not_applicable" if not applicable else
            "matches_proposal" if len(matches) >= expected else "review",
            "expected_matches": expected if applicable else None,
            "matches": matches, "commands": evidence}
