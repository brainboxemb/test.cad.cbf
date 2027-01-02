Feature: Complete sketch extrusion with disconnected regions

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Extrude the complete three-circle sketch once. Check three independent
    #   bodies or one stock with all three regions applied, including edits.
    # rules: [SKETCH-01, EXTRUDE-01, JOIN, CUT-01, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | multi_region_extrusion/standalone | three disconnected regions create three bodies |
      | multi_region_extrusion/symmetric-join | three half-embedded regions join the stock |
      | multi_region_extrusion/symmetric-cut | three half-embedded regions cut the stock |
