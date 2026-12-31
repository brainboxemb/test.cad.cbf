Feature: Selected upstream SolidCraft regressions
  Port high-value geometry and feature-history cases independently.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >
    #   Check original dimensions, independent material and native edit restoration.
    # rules: [JOIN, CUT-01, FILLET-01, CHAMFER-01, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | solidcraft_oracle/coaxial-extrudes | coaxial extrudes |
      | solidcraft_oracle/coaxial-cylinders | coaxial cylinders |
      | solidcraft_oracle/overlapping-explicit | overlapping explicit |
      | solidcraft_oracle/chamfer-then-fillet | chamfer then fillet |
      | solidcraft_oracle/octagonal-then-fillet | octagonal then fillet |
      | solidcraft_oracle/lid-ribs-explicit | lid ribs explicit |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >
    #   Repeat the actual native features and check overlapping geometry.
    # rules: [PATTERN-07, JOIN, CUT-01, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | solidcraft_oracle/overlapping-features | overlapping features |
      | solidcraft_oracle/lid-ribs-patterned | lid ribs patterned |
