Feature: Port earlier CAD regressions
  The model must satisfy the independently specified geometry or the specified refusal.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Port circular bores, composite cutters and joined roots from CBPF, plus
    #   refusal of a removed face. The migration document lists differences.
    # rules: [EDGE-01, EDGE-04, PATTERN-03]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | regression/circular-4-d4 | 4 bores, diameter 4, both rims |
      | regression/circular-4-d6 | 4 bores, diameter 6, both rims |
      | regression/circular-6-d4 | 6 bores, diameter 4, both rims |
      | regression/circular-6-d6 | 6 bores, diameter 6, both rims |
      | regression/circular-8-d4 | 8 bores, diameter 4, both rims |
      | regression/circular-8-d6 | 8 bores, diameter 6, both rims |
      | regression/composed-blind-2 | 2 stepped blind bores |
      | regression/composed-blind-3 | 3 stepped blind bores |
      | regression/composed-blind-4 | 4 stepped blind bores |
      | regression/join-root-chamfer | concave root chamfer |
      | regression/join-root-fillet | concave root fillet |
      | regression/refuse-missing-edge | missing edge |
