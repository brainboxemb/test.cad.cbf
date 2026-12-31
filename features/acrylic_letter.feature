Feature: Actual Acrylic Letter Clamp subparts
  Test the original side guide and hooked frame without changing the catalog design.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the original profile, guide clearances and all specified native
    #   radius and extension edits, or the pre-rounding frame intermediate.
    # rules: [FILLET-01, EDGE-04, CUT-01, FACE-01, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | acrylic_letter/side-jaw | all edge rounds and original native edits |
      | acrylic_letter/side-frame-before-rounding | original X frame and side guides before final rounds |
      | acrylic_letter/side-frame | full frame and all final edge rounds |
      | acrylic_letter/letter-h | native text in the original font |
      | acrylic_letter/side-assembly | complete linked clamp and original edits |
