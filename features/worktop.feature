Feature: Combined worktop geometry
  Revolved bores, diagonal through slots and both types of chamfer retain their locations and dimensions.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Reduced CBPF worktop with revolved bores, diagonal through slots and two
    #   types of chamfer. Check each local opening and corner against analytic
    #   geometry.
    # rules: [EDGE-04, PATTERN-03, THROUGH-01]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | worktop/h8-b0p5-c2 | thickness 8, opening bevel 0.5, corner 2 |
      | worktop/h8-b0p5-c4 | thickness 8, opening bevel 0.5, corner 4 |
      | worktop/h8-b1-c2 | thickness 8, opening bevel 1, corner 2 |
      | worktop/h8-b1-c4 | thickness 8, opening bevel 1, corner 4 |
      | worktop/h10-b0p5-c2 | thickness 10, opening bevel 0.5, corner 2 |
      | worktop/h10-b0p5-c4 | thickness 10, opening bevel 0.5, corner 4 |
      | worktop/h10-b1-c2 | thickness 10, opening bevel 1, corner 2 |
      | worktop/h10-b1-c4 | thickness 10, opening bevel 1, corner 4 |
      | worktop/h12-b0p5-c2 | thickness 12, opening bevel 0.5, corner 2 |
      | worktop/h12-b0p5-c4 | thickness 12, opening bevel 0.5, corner 4 |
      | worktop/h12-b1-c2 | thickness 12, opening bevel 1, corner 2 |
      | worktop/h12-b1-c4 | thickness 12, opening bevel 1, corner 4 |
