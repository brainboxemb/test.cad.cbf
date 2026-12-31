Feature: Actual Acrylic Letter Clamp parts and assembly
  Test the original side and inward-insertion guides without changing the catalog design.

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
      | acrylic_letter/vertical-bridge | original vertical bridge and all final rounds |
      | acrylic_letter/vertical-rail | inward entry and stop sockets, final rounds |
      | acrylic_letter/vertical-jaw | three teeth and native clearance edits |
      | acrylic_letter/top-frame | top frame |
      | acrylic_letter/top-jaw | top jaw |
      | acrylic_letter/top-assembly | top assembly |
      | acrylic_letter/top-frame-loft | top frame loft |
      | acrylic_letter/top-jaw-loft | top jaw loft |
      | acrylic_letter/vertical-assembly | vertical assembly |
