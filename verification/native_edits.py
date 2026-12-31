"""Change a parameter in the current CAD design without rebuilding the model.

The commands match the CBF native parameter probes. The caller owns the session.
"""


def change(backend, cad, name, value, operation="parameter"):
    """Set one existing parameter using the selected CAD command."""
    from cbf.backends import Command

    if operation == "configuration":
        if cad == "solidcraft":
            backend.send([Command("config.activate", {"row": value})])
        elif cad == "mitcad":
            backend.design.run(Command("apply_configuration", {"name": value}))
        else:
            raise ValueError(f"Unknown CAD backend: {cad}")
        return
    if operation != "parameter":
        raise ValueError(f"Unknown edit operation: {operation}")
    if cad == "solidcraft":
        backend.send([Command("parameters.change", {"name": name, "expression": value})])
    elif cad == "mitcad":
        backend.design.run(Command("set_parameter", {"name": name, "value": value}))
    else:
        raise ValueError(f"Unknown CAD backend: {cad}")
