Feature: Track faces through topology changes
  All surviving portions of the merged top are chamfered, including after a slot and rotation.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Three tops merge; a slot may then split the top. Check the full perimeter of
    #   every surviving piece and unchanged material.
    # rules: [EDGE-02, EDGE-05]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | topology/merged-left-slot0-z0 | left operand, slot 0, rotation 0 |
      | topology/merged-left-slot0-z90 | left operand, slot 0, rotation 90 |
      | topology/merged-left-slot1-z0 | left operand, slot 1, rotation 0 |
      | topology/merged-left-slot1-z90 | left operand, slot 1, rotation 90 |
      | topology/merged-middle-slot0-z0 | middle operand, slot 0, rotation 0 |
      | topology/merged-middle-slot0-z90 | middle operand, slot 0, rotation 90 |
      | topology/merged-middle-slot1-z0 | middle operand, slot 1, rotation 0 |
      | topology/merged-middle-slot1-z90 | middle operand, slot 1, rotation 90 |
      | topology/merged-right-slot0-z0 | right operand, slot 0, rotation 0 |
      | topology/merged-right-slot0-z90 | right operand, slot 0, rotation 90 |
      | topology/merged-right-slot1-z0 | right operand, slot 1, rotation 0 |
      | topology/merged-right-slot1-z90 | right operand, slot 1, rotation 90 |
