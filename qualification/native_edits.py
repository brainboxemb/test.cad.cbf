"""Change a parameter in the current CAD design without rebuilding the model.

The commands match the CBF native parameter probes. The caller owns the session.
"""


def change(backend, cad, name, value):
    """Set one existing parameter using the selected CAD command."""
    from cbf.backends import Command

    if cad == "solidcraft":
        backend.send([Command("parameters.change", {"name": name, "expression": value})])
    elif cad == "mitcad":
        backend.design.run(Command("set_parameter", {"name": name, "value": value}))
    else:
        raise ValueError(f"Unknown CAD backend: {cad}")
