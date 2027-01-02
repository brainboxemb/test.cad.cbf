Feature: Actual CBPF tutorial parts on CBF
  Preserve original geometry and native parameter edits.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Build the original tutorial in both CAD programs, then apply each
    #   original parameter edit and restore nominal geometry in the native design.
    # rules: [SKETCH-01, EXTRUDE-01, MIRROR-01, HOLE-01, PARAMETER-01, FILLET-01, SKETCH-05]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | tutorial_brackets/inclined-clevis | grouped mirror of ear, boss and communicating bore |
      | tutorial_brackets/counterbored-c | slot, open section, mirrored corners and counterbore |
      | tutorial_brackets/inclined-clevis-control | mirror separate pin cut as well as ear and boss |
      | tutorial_brackets/counterbored-c-control | coaxial cutting sketches instead of named-face Hole |
      | tutorial_brackets/split-clamp-block | split block with patterned ribs, mirrored cuts and seven fillet groups |
      | tutorial_brackets/split-clamp-block-fixed-count | fixed three-rib control with the same seven fillet groups |
