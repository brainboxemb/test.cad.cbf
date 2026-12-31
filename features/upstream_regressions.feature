Feature: Reproduce upstream pocket hole and configuration anchor problems
  Check both original API calls against independent geometry and control models.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Measure a drilled pocket or change the size of an anchored box in
    #   the native design, retaining the original API usage and expected material.
    # rules: [HOLE-01, ANCHOR-01, PARAMETER-01, CONFIGURATION-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | upstream_regressions/pocket-floor-hole | drill the floor of a cut pocket |
      | upstream_regressions/pocket-floor-control | drill before cutting the pocket |
      | upstream_regressions/configuration-anchor | switch anchored-box configurations |
      | upstream_regressions/parameter-anchor-control | edit the anchored box parameter |
