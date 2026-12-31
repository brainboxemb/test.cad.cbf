Feature: Targeted geometry of native holes, scaling and compensation
  Test public operations in isolation with independent analytic expectations.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check native hole dimensions and edits, anchored anisotropic scaling
    #   and bounded printer compensation without relying on measured geometry.
    # rules: [HOLE-01, HOLE-02, HOLE-03, SCALE-01, SCALE-02, SCALE-03, COMPENSATION-01, COMPENSATION-02, COMPENSATION-04, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | api_geometry/native-countersink | native countersink edits |
      | api_geometry/native-counterbore | native counterbore edits |
      | api_geometry/native-drill-point | native blind drill point edits |
      | api_geometry/scale-before-hole | anisotropic scale then drill |
      | api_geometry/scale-after-hole | drill then anisotropic scale |
      | api_geometry/scale-before-control | direct dimensions before drilling |
      | api_geometry/printer-compensation | bounded one and two sided compensation |
