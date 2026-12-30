Feature: Native parameters in primitive and finishing operations
  Check both dimensions and local material after changing the native model.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Edit a primitive dimension, finishing size or placement in the open
    #   design, then return to the original parameter value. Verify every state.
    # rules: [PARAMETER-01, CONE-01, SPH-01, TORUS-01, EXTRUDE-01, HOLE-01, FILLET-01, CHAMFER-01, DRAFT-01, MIRROR-01, CIRCULAR-01]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | parameter_primitives/cone-top-radius | cone top radius |
      | parameter_primitives/sphere-radius | sphere radius |
      | parameter_primitives/torus-minor-radius | torus minor radius |
      | parameter_primitives/extrude-height | extrude height |
      | parameter_primitives/blind-hole-size | blind hole size |
      | parameter_primitives/fillet-size | fillet size |
      | parameter_primitives/chamfer-size | chamfer size |
      | parameter_primitives/draft-angle | draft angle |
      | parameter_primitives/sketch-circle-position | sketch circle position |
      | parameter_primitives/mirror-plane-offset | mirror plane offset |
      | parameter_primitives/circular-solid-sweep | circular solid sweep |
      | parameter_primitives/tapered-box-top | tapered box top |
