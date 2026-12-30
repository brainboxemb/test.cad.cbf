"""Verify the native feature-target check without loading CBF or a CAD program."""
from types import SimpleNamespace

from qualification.feature_plan import feature_errors, pattern_targets


def test_native_feature_targets():
    """Body repetition cannot satisfy an explicit feature-chain requirement."""
    messages = [
        SimpleNamespace(name="solid.pattern.circular",params={"features":["Cut","Chamfer"]}),
        SimpleNamespace(name="add_feature",params={"def":{"type":"rectangular_pattern",
                        "objects":{"type":"features","features":["F1","F2","F3"]}}}),
        SimpleNamespace(name="sketch.pattern.rectangular",params={}),
    ]
    patterns = pattern_targets(messages)
    assert not feature_errors(patterns,(2,3))
    assert not feature_errors(patterns,(2,None))
    assert feature_errors(patterns,(1,3))
    assert feature_errors(patterns,(2,))
    body = pattern_targets([SimpleNamespace(name="solid.pattern.rectangular",
                                           params={"bodies":["B1"]})])
    assert feature_errors(body,(1,))
    assert not feature_errors(body,())
