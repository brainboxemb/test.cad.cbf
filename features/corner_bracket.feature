Feature: Actual catalog corner bracket
  Reproduce the complete CBPF corner bracket with its original geometry contract.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the exact catalog variant or an explicitly identified diagnostic
    #   stage, including the original seat cross sections and corner profile.
    # rules: [FACE-01, EDGE-04, CHAMFER-01, FILLET-01, REVOLVE-01, PATTERN-07]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | corner_bracket/fillet-outline | complete R4 bracket with named arc |
      | corner_bracket/sharp | complete sharp variant |
      | corner_bracket/chamfer | complete beveled inner corner |
      | corner_bracket/seats-only | isolate four original revolved seats |
      | corner_bracket/native-profile-stage | original native corner machining |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Build the full R4 design and change the original parameters in the
    #   existing native document. No model rebuild between changes.
    # rules: [PARAMETER-01, FACE-01, PATTERN-07]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | corner_bracket/fillet | complete R4 bracket and cumulative native edits |
