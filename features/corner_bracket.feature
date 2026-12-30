Feature: Actual catalog corner bracket
  Reproduce the complete CBPF corner bracket with its original geometry contract.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check diagnostic stages and selective-relief alternatives against
    #   independently calculated geometry. No reduced model replaces the product.
    # rules: [FACE-01, EDGE-04, CHAMFER-01, FILLET-01, REVOLVE-01, PATTERN-07]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | corner_bracket/seats-only | isolate four original revolved seats |
      | corner_bracket/native-profile-stage | original native corner machining |
      | corner_bracket/sharp-selective-relief | sharp corner with explicit original face pairs |
      | corner_bracket/chamfer-selective-relief | beveled corner with explicit original face pairs |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Build the original complete variant and apply the original cumulative
    #   parameter sequence, without rebuilding between edits.
    # rules: [PARAMETER-01, FACE-01, PATTERN-07]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | corner_bracket/fillet | original R4 geometry and all twelve cumulative edits |
      | corner_bracket/fillet-outline | named arc R4 geometry and all twelve cumulative edits |
      | corner_bracket/sharp | sharp variant and eleven cumulative edits |
      | corner_bracket/chamfer | chamfer variant and twelve cumulative edits |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Start from the nominal design independently of the cumulative sequence.
    #   Change both direct diameters and verify persistence in the native file.
    # rules: [PARAMETER-01, SAVE-01, PATTERN-07]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the original nominal document and edited diameters must survive native save and reopen
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | corner_bracket/fillet-diameters | native fillet and direct diameter persistence |
      | corner_bracket/sharp-diameters | sharp corner and direct diameter persistence |
      | corner_bracket/chamfer-diameters | beveled corner and direct diameter persistence |
