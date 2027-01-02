Feature: Apply the complete patterned sketch

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >
    #   Use one circle and a linked linear sketch pattern, then extrude the
    #   complete sketch once. Check all three regions after independent edits.
    # rules: [SKETCH-01, SKETCH-05, EXTRUDE-01, JOIN, CUT-01, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | patterned_sketch_extrusion/symmetric-join | join three linked sketch regions |
      | patterned_sketch_extrusion/symmetric-cut | cut three linked sketch regions |
