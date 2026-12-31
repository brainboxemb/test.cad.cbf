Feature: Actual guide rail square
  Retain the complete ribbed original parts and evaluate CBF Dovetail alternatives.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the angled guides, reinforced webs, locator ramp, native edits
    #   and sliding printed parts at all original travel positions.
    # rules: [DOVETAIL-01, DOVETAIL-02, DOVETAIL-03, PARAMETER-01, PATTERN-07]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | guide_rail_square/base-original | complete base with original section |
      | guide_rail_square/jaw-original | complete jaw with original section |
      | guide_rail_square/printed-assembly-original | complete printed-assembly with original section |
      | guide_rail_square/base-api | complete base with CBF Dovetail section |
      | guide_rail_square/jaw-api | complete jaw with CBF Dovetail section |
      | guide_rail_square/printed-assembly-api | complete printed-assembly with CBF Dovetail section |
      | guide_rail_square/base-original-fixed | full base with original dovetail, fixed plate dimensions |
      | guide_rail_square/jaw-original-fixed | full jaw with original dovetail, fixed plate dimensions |
      | guide_rail_square/printed-assembly-original-fixed | full printed-assembly with original dovetail, fixed plate dimensions |
      | guide_rail_square/base-api-fixed | full base with api dovetail, fixed plate dimensions |
      | guide_rail_square/jaw-api-fixed | full jaw with api dovetail, fixed plate dimensions |
      | guide_rail_square/printed-assembly-api-fixed | full printed-assembly with api dovetail, fixed plate dimensions |
      | guide_rail_square/full-assembly-original-fixed | full original three-solid square and reference rail |
      | guide_rail_square/full-assembly-api-fixed | full Dovetail three-solid square and reference rail |
