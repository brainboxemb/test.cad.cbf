Feature: Nested and redirected through cuts
  Verify native patterns and expanded cuts in the cases where native feature repetition is insufficient.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check retained and skipped locations, cuts through separate plates,
    #   top-rim selection, and copies turned away from the original plane.
    # rules: [THROUGH-01, THROUGH-02, PATTERN-03, PATTERN-05, EDGE-04]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | through_patterns/grid | grid |
      | through_patterns/grid-skip | grid skip |
      | through_patterns/nested | nested |
      | through_patterns/nested-skip | nested skip |
      | through_patterns/nested-chamfer | nested chamfer |
      | through_patterns/nested-skip-chamfer | nested skip chamfer |
      | through_patterns/mirrored-rows | mirrored rows |
      | through_patterns/stack-lower-face | stack lower face |
      | through_patterns/stack-upper-face | stack upper face |
      | through_patterns/stack-plane | stack plane |
      | through_patterns/cross-circle | cross circle |
      | through_patterns/cross-square | cross square |
      | through_patterns/mirrored-rows-single | mirrored rows single |
      | through_patterns/mirrored-rows-plane | mirrored rows plane |
      | through_patterns/mirrored-rows-explicit | mirrored rows explicit |
      | through_patterns/mirrored-rows-finite | mirrored rows finite |
      | through_patterns/asymmetric-mirror | asymmetric mirror |
      | through_patterns/asymmetric-explicit | asymmetric explicit |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Increase and decrease the native plate thickness, then restore it.
    #   A through cut follows the full thickness; a fixed tool has its own depth.
    # rules: [THROUGH-01, PARAMETER-01]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | through_patterns/thickness-through | through cut follows thickness |
      | through_patterns/thickness-fixed | fixed cut keeps its depth |
