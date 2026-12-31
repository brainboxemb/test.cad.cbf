Feature: Actual MFT Flex Bench Dog
  Retain the original catalog geometry and separately test the requested rounded slot roofs.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the complete worktop dog, exact engraving, collar and chamfers,
    #   rounded XY cross, roof shape and native parameter changes.
    # rules: [CONE-01, CHAMFER-01, FILLET-01, EDGE-04, OUTLINE-02, PARAMETER-01, CONFIGURATION-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | flex_bench_dog/flat | original flat roof baseline |
      | flex_bench_dog/rounded-tool | continuous roof rounding on the cross cutter |
      | flex_bench_dog/rounded-after-cut | same roof by selecting cut-generated edges |
      | flex_bench_dog/arched-slot | true semicircular mouth in two vertical profiles |
      | flex_bench_dog/flat-revolved | same flat model and native Free Installed changes |
      | flex_bench_dog/flat-revolved-direct | flat roof direct Free Installed parameter edits |
      | flex_bench_dog/arched-revolved-direct | true semicircle with direct Free Installed edits |
