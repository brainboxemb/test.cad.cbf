Feature: Follow a partially clipped merged face
  The same floor is produced by two overlapping pockets. A sample at the second
  pocket's center may fall outside the stock. Either surviving floor reference
  must identify the concave edge along the first pocket wall.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Two overlapping pockets share a floor. A cutter's representative point may
    #   be outside the stock. Either surviving floor reference must select the same
    #   edge; QF-001 remains open.
    # rules: [EDGE-05, ARCH-EDGE-01]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | clipped_faces/x28-a-first-a | second pocket center x=28, a-first, choose a floor |
      | clipped_faces/x28-a-first-b | second pocket center x=28, a-first, choose b floor |
      | clipped_faces/x28-b-first-a | second pocket center x=28, b-first, choose a floor |
      | clipped_faces/x28-b-first-b | second pocket center x=28, b-first, choose b floor |
      | clipped_faces/x31-a-first-a | second pocket center x=31, a-first, choose a floor |
      | clipped_faces/x31-a-first-b | second pocket center x=31, a-first, choose b floor |
      | clipped_faces/x31-b-first-a | second pocket center x=31, b-first, choose a floor |
      | clipped_faces/x31-b-first-b | second pocket center x=31, b-first, choose b floor |
      | clipped_faces/x34-a-first-a | second pocket center x=34, a-first, choose a floor |
      | clipped_faces/x34-a-first-b | second pocket center x=34, a-first, choose b floor |
      | clipped_faces/x34-b-first-a | second pocket center x=34, b-first, choose a floor |
      | clipped_faces/x34-b-first-b | second pocket center x=34, b-first, choose b floor |
      | clipped_faces/x37-a-first-a | second pocket center x=37, a-first, choose a floor |
      | clipped_faces/x37-a-first-b | second pocket center x=37, a-first, choose b floor |
      | clipped_faces/x37-b-first-a | second pocket center x=37, b-first, choose a floor |
      | clipped_faces/x37-b-first-b | second pocket center x=37, b-first, choose b floor |
