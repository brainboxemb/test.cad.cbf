Feature: Actual fixed HUB75 panel
  Reproduce both purchased panel representations and isolate native hole and taper routes.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the fixed measured geometry, bore floors, exact component pose,
    #   eight-body inventory where applicable, no interference and native reopen.
    # rules: [HOLE-01, HOLE-02, DRAFT-01, COMPONENT-02, SAVE-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match
    And the fixed native document must survive save and reopen

    Examples:
      | case | intent |
      | hub75_panel/basic | original upright envelope |
      | hub75_panel/housing | complete housing with 24 ordered cylinder cuts |
      | hub75_panel/detailed | complete eight-body detailed panel |
      | hub75_panel/housing-native-holes | native relief holes, counterbores and blind mounting bores |
      | hub75_panel/detailed-native-holes | full detailed panel with native hole route |
      | hub75_panel/detailed-tapered | full detailed panel using the tapered primitive |
