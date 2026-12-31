"""Read the actual saved native document and verify shared component definitions.

The supported file structures are SolidCraft's ZIP document.json and
MitCAD's version-2 JSON. A format or schema change must fail visibly;
there is no geometry-only fallback for this check.
"""

import json
from collections import Counter
from math import isclose
from zipfile import ZipFile

IDENTITY = ((1,0,0,0),(0,1,0,0),(0,0,1,0))
ROTATED = ((-1,0,0,0),(0,-1,0,0),(0,0,1,0))


def matrix(raw, *, row_vectors=False):
    """Normalize native affine matrices to a column-vector 3x4 transform.

    SolidCraft stores a row-vector 4x4 transform, MitCAD a column-vector
    3x4 transform. Missing transforms mean identity.
    """
    if raw is None:
        return IDENTITY
    if row_vectors:
        if len(raw)!=4 or any(len(row)!=4 for row in raw):
            raise ValueError("Invalid SolidCraft occurrence transform dimensions")
        raw = tuple(zip(*raw,strict=True))
    if len(raw) == 4:
        if tuple(raw[3]) != (0,0,0,1):
            raise ValueError("Invalid homogeneous transform")
        raw = raw[:3]
    if len(raw) != 3 or any(len(row) != 4 for row in raw):
        raise ValueError("Invalid occurrence transform dimensions")
    return tuple(tuple(float(x) for x in row) for row in raw)


def read_native(path, cad):
    """Return file-format-independent IDs, occurrences, features and user parameters."""
    if cad == "solidcraft":
        with ZipFile(path) as archive:
            document = json.loads(archive.read("document.json"))
        if not document["format"].startswith("solidcraft/"):
            raise ValueError("Not a SolidCraft document")
        id_key, root_id = "id", 0
        user_parameters = [p for p in document["params"] if not p["model"]]
        expression_key = "expr"
    elif cad == "mitcad":
        document = json.loads(path.read_text(encoding="utf-8"))
        if document["format"] != "mitcad" or document["version"] != 2:
            raise ValueError("Unsupported MitCAD document format")
        id_key, root_id = "uid", "C0"
        user_parameters = [p for p in document["parameters"] if not p.get("owner")]
        expression_key = "expression"
    else:
        raise ValueError(f"Unknown CAD backend: {cad}")
    components = [{"id": c[id_key], "name": c["name"]} for c in document["components"]]
    occurrences = [{"id": o[id_key], "component": o["component"],
                    "parent": o["parent"], "transform": matrix(o.get("transform"), row_vectors=cad=="solidcraft")}
                   for o in document["occurrences"]]
    parameters = [{"name": p["name"], "expression": p[expression_key], "unit": p["unit"]}
                  for p in user_parameters]
    features = [{"id": f[id_key], "component": f["component"], "type": f["type"]}
                for f in document["features"]]
    return {"format": document["format"], "root_id": root_id, "components": components,
            "occurrences": occurrences, "parameters": parameters, "features": features}


def close_matrix(actual, expected):
    """Compare affine placements without relying on occurrence list order."""
    return all(isclose(a,b,abs_tol=1e-9,rel_tol=0)
               for left,right in zip(actual,expected,strict=True)
               for a,b in zip(left,right,strict=True))


def literal(expression, unit):
    """Parse a saved literal, not an arbitrary CAD formula."""
    expression = expression.strip()
    if unit and expression.endswith(unit):
        expression = expression[:-len(unit)].strip()
    return float(expression)


def structure_errors(data, expected, edits=()):
    """Check that the original component tree and all named parameters are preserved."""
    errors = []
    components = data["components"]
    ids = {c["id"] for c in components}
    names = {c["name"]:c["id"] for c in components}
    expected_names = {expected.root, *(name for name,_ in expected.children)}
    if len(ids) != len(components) or len(names) != len(components) or set(names) != expected_names:
        errors.append("Native component definitions do not match the original names exactly")
        return errors
    root = names[expected.root]
    occurrences = data["occurrences"]
    if len({o["id"] for o in occurrences}) != len(occurrences):
        errors.append("Duplicate occurrence ID")
    if len(occurrences) != 1+sum(count for _,count in expected.children):
        errors.append("Incorrect number of native occurrences")
    if any(o["component"] not in ids for o in occurrences):
        errors.append("Occurrence refers to an unknown component")
    root_instances = [o for o in occurrences if o["component"] == root]
    if (len(root_instances) != 1 or root_instances[0]["parent"] != data["root_id"]
            or not close_matrix(root_instances[0]["transform"], expected.root_transform)):
        errors.append("Assembly root occurrence does not have the expected placement under the document root")
    for name,count in expected.children:
        rows = [o for o in occurrences if o["component"] == names[name]]
        targets = [IDENTITY] if count == 1 else [IDENTITY, ROTATED] if count == 2 else []
        if not targets or len(rows) != count or any(o["parent"] != root for o in rows):
            errors.append(f"{name}: wrong occurrence count or parent")
            continue
        remaining = list(rows)
        for target in targets:
            matches = [i for i,o in enumerate(remaining) if close_matrix(o["transform"],target)]
            if len(matches) != 1:
                errors.append(f"{name}: missing or duplicate expected native placement {target}")
            else:
                remaining.pop(matches[0])
    # Each leaf must own actual native modelling features, not empty definitions.
    owners = Counter(f["component"] for f in data["features"])
    if not expected.children and not owners[root]:
        errors.append("Fixed component has no native modeling features")
    for name,_ in expected.children:
        if not owners[names[name]]:
            errors.append(f"{name}: no native features in its shared definition")
    if any(f["component"] not in ids for f in data["features"]):
        errors.append("Feature has an unknown component owner")
    if len({f["id"] for f in data["features"]}) != len(data["features"]):
        errors.append("Duplicate feature ID")
    counts = Counter(f["type"] for f in data["features"])
    for kind, count in expected.feature_counts:
        if counts[kind] != count:
            errors.append(f"Native {kind} features: {counts[kind]}, expected {count}")
    parameters = {name:(value,unit) for name,value,unit in expected.parameters}
    for edit in edits:
        if edit.operation != "parameter" or edit.name not in parameters:
            raise ValueError(f"Unexpected native assembly edit: {edit.name}")
        _,unit = parameters[edit.name]
        parameters[edit.name] = (literal(edit.value,unit),unit)
    actual = {p["name"]:p for p in data["parameters"]}
    if set(actual) != set(parameters) or len(actual) != len(data["parameters"]):
        errors.append("Saved user parameter names differ from the original table")
    for name,(value,unit) in parameters.items():
        p = actual.get(name)
        if p is None:
            continue
        try:
            if p["unit"] != unit or not isclose(literal(p["expression"],unit),value,
                                               abs_tol=1e-9,rel_tol=0):
                errors.append(f"{name}: saved value or unit does not match {value} {unit}")
        except ValueError:
            errors.append(f"{name}: expected a saved literal, got {p['expression']}")
    return errors


def identity_errors(before, after):
    """A parameter edit must not recreate or duplicate native component or feature IDs."""
    errors = []
    for key in ("components","occurrences","features"):
        def indexed(data):
            return {item["id"]:item for item in data[key]}
        if indexed(before) != indexed(after):
            errors.append(f"Native {key} changed identity, placement or ownership after edit")
    return errors
