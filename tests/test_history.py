"""Check that command-plan review distinguishes bodies from features."""
from types import SimpleNamespace
from qualification.history import native_history


def test_pattern_targets():
    """A body pattern must not satisfy a feature-pattern proposal."""
    body = SimpleNamespace(name="solid.pattern.rectangular", params={"bodies":["Body1"]})
    feature = SimpleNamespace(name="solid.pattern.rectangular", params={"features":["Cut"]})
    assert native_history([body],"solidcraft","feature_pattern")["status"] == "review"
    assert native_history([feature],"solidcraft","feature_pattern")["status"] == "matches_proposal"
    mit = SimpleNamespace(name="add_feature",params={"def":{"type":"rectangular_pattern","objects":{"type":"features","features":["F3"]}}})
    assert native_history([mit],"mitcad","feature_pattern")["status"] == "matches_proposal"
