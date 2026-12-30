Feature: Practical native feature chains
  Exercise the feature-step pattern API introduced by CBF PR 61.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Verify the final geometry, suppressed locations and native pattern targets.
    # rules: [PATTERN-07, PATTERN-08, EDGE-04]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | feature_chains/nested-tooling-plate | nested tooling plate |
      | feature_chains/mounting-posts-body-tool | mounting posts body tool |
      | feature_chains/mounting-posts-explicit-tool | mounting posts explicit tool |
      | feature_chains/mounting-posts-steps | mounting posts steps |
      | feature_chains/nested-tooling-row-before | nested tooling row before |
      | feature_chains/nested-tooling-row-after | nested tooling row after |
      | feature_chains/nested-tooling-row-explicit | nested tooling row explicit |
      | feature_chains/nested-tooling-unfinished | nested tooling unfinished |
      | feature_chains/nested-tooling-explicit | nested tooling explicit |
      | feature_chains/counterbored-flange-fresh-six | counterbored flange fresh six |
      | feature_chains/pin-fin-heatsink-fresh-four | pin fin heatsink fresh four |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Inspect the actual pattern commands and change the parameter in the open
    #   design. Verify all retained, added and obsolete material locations.
    # rules: [PATTERN-07, PARAMETER-01, RECT-02, EDGE-04]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | feature_chains/counterbored-flange | repeat counterbore and chamfer as the count changes |
      | feature_chains/pin-fin-heatsink | repeat joined pins and root fillets as the grid grows |
      | feature_chains/rounded-rim | radius edits preserve the upper rim chamfer |
