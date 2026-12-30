Feature: Native parameter changes
  Change parameters in the open CAD design, without rebuilding from Python; compare every state, including the return to the start.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Change parameters in the open CAD design, without rebuilding from Python; compare every state, including the return to the start.
    # rules: [PARAMETER-01, RECT-02, PATTERN-03]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match
    Then every native parameter edit must preserve the expected geometry

    Examples:
      | case | intent |
      | parameter_edits/rectangle-radius | rectangle radius |
      | parameter_edits/rectangle-radius-rotated | rectangle radius rotated |
      | parameter_edits/rectangle-linked-size | rectangle linked size |
      | parameter_edits/outline-radius | outline radius |
      | parameter_edits/ellipse-major-crosses | ellipse major crosses |
      | parameter_edits/ellipse-minor-crosses | ellipse minor crosses |
      | parameter_edits/circular-sketch-six | circular sketch six |
      | parameter_edits/circular-sketch-eight | circular sketch eight |
      | parameter_edits/solid-pattern-count | solid pattern count |
      | parameter_edits/cylinder-radius-position | cylinder radius position |
      | parameter_edits/configuration-rounded-corner | configuration rounded corner |
      | parameter_edits/configuration-solid-fillet | configuration solid fillet |
      | parameter_edits/arc-rounded-parameter | arc rounded parameter |
      | parameter_edits/arc-rounded-literal | arc rounded literal |
      | parameter_edits/arc-rounded-solid | arc rounded solid |
      | parameter_edits/outline-concave-radius | outline concave radius |
      | parameter_edits/through-pattern-count | through pattern count |
