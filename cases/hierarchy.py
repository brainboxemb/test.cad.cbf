"""Group case IDs into named designs without changing paths or test execution."""

import json
import re
from pathlib import Path


def hierarchy(cases):
    """Expand the design index and require every case to belong to one group.

    A group is a test-design concept, not a claim that its variants are
    geometrically identical. IDs remain stable for findings and saved links.
    """
    categories = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
    registered = {case.id for case in cases}
    seen = set()
    for category in categories:
        for family in category["families"]:
            names = sorted(case.split("/", 1)[1] for case in registered
                           if case.startswith(family["id"] + "/"))
            for model in family["models"]:
                pattern = model.pop("match")
                members = [name for name in names if re.fullmatch(pattern, name)]
                if not members or model["representative"] not in members:
                    raise ValueError(f"Empty group or missing representative: {family['id']}/{model['id']}")
                ids = {family["id"] + "/" + name for name in members}
                if seen & ids:
                    raise ValueError(f"Cases belong to multiple design groups: {seen & ids}")
                seen |= ids
                model["cases"] = members
    if seen != registered:
        raise ValueError(f"Cases missing from design index: {registered-seen}")
    return categories
