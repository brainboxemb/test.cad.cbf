Feature: Actual MFT rail corner insert and brackets
  Reproduce the original catalog parts, including the front and rear variants.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the complete corner insert with exact arcs, both clip pairs,
    #   selective root rounds and native dimension changes.
    # rules: [OUTLINE-02, FILLET-01, EDGE-04, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | mft_rail/insert | full insert with explicit perpendicular clips |
      | mft_rail/insert-mirrored | full insert with native mirror of clips |
      | mft_rail/insert-sharp | independent control before root rounds |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check full rounded frame and foot, original entry bevels, native
    #   rail-bore patterns and flat M8 seat, including bore edits.
    # rules: [OUTLINE-02, CHAMFER-01, PATTERN-07, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | mft_rail/corner-front | full front corner bracket |
      | mft_rail/corner-rear | full reflected rear corner bracket |
      | mft_rail/support-front | full front rail seam support |
      | mft_rail/support-rear | full rear rail seam support |
