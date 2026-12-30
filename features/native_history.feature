Feature: Native CAD command history
  Check the resulting geometry, then record whether the native command plan matches the proposed CAD history. The history target is a review item, not an accepted design decision.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the resulting geometry, then record whether the native command plan matches the proposed CAD history. The history target is a review item, not an accepted design decision.
    # rules: [RECT-02, PATTERN-03, CUT-03, MIRROR-02]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match
    And inspect the proposed native CAD history

    Examples:
      | case | intent |
      | native_history/rounded-rectangle | rounded rectangle |
      | native_history/cut-pattern | cut pattern |
      | native_history/join-pattern | join pattern |
      | native_history/through-pattern | through pattern |
      | native_history/finished-pattern | finished pattern |
      | native_history/mirrored-cut | mirrored cut |
      | native_history/three-cuts | three cuts |
