Feature: Actual bathroom gap shelf printed parts and dovetail variants
  Preserve the catalog design and separately evaluate the CBF Dovetail API.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Compare the actual printed geometry, native parameter changes,
    #   blind stops, pad seats, guide holes, cut windows and assembly placement.
    # rules: [DOVETAIL-01, DOVETAIL-02, DOVETAIL-03, DOVETAIL-04, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | bathroom_shelf/tray-original | complete tray with original section |
      | bathroom_shelf/support-original | complete support with original section |
      | bathroom_shelf/housing-original | complete housing with original section |
      | bathroom_shelf/cover-original | complete cover with original section |
      | bathroom_shelf/printed-assembly-original | complete printed-assembly with original section |
      | bathroom_shelf/tray-api | complete tray with CBF Dovetail section |
      | bathroom_shelf/support-api | complete support with CBF Dovetail section |
      | bathroom_shelf/housing-api | complete housing with CBF Dovetail section |
      | bathroom_shelf/cover-api | complete cover with CBF Dovetail section |
      | bathroom_shelf/printed-assembly-api | complete printed-assembly with CBF Dovetail section |
      | bathroom_shelf/guide-bolt | original socket-head guide bolt |
      | bathroom_shelf/guide-sleeve | original printable guide sleeve |
      | bathroom_shelf/guide-washer | original large washer |
      | bathroom_shelf/guide-nut | original hexagonal locknut envelope |
      | bathroom_shelf/full-assembly-original | all 31 solids with original dovetails |
      | bathroom_shelf/full-assembly-api | all 31 solids with CBF Dovetail |
