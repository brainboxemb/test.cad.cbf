Feature: Shell and cut merged faces
  All three source faces refer to the same opening, and the floor has exactly the requested holes.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Open the merged top of three joined boxes. Check the remaining wall, floor
    #   and the selected number of holes.
    # rules: [SHELL-02, PATTERN-03]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | shell/left-t1-holes2 | open left, wall 1, 2 floor holes |
      | shell/left-t1-holes3 | open left, wall 1, 3 floor holes |
      | shell/left-t2-holes2 | open left, wall 2, 2 floor holes |
      | shell/left-t2-holes3 | open left, wall 2, 3 floor holes |
      | shell/middle-t1-holes2 | open middle, wall 1, 2 floor holes |
      | shell/middle-t1-holes3 | open middle, wall 1, 3 floor holes |
      | shell/middle-t2-holes2 | open middle, wall 2, 2 floor holes |
      | shell/middle-t2-holes3 | open middle, wall 2, 3 floor holes |
      | shell/right-t1-holes2 | open right, wall 1, 2 floor holes |
      | shell/right-t1-holes3 | open right, wall 1, 3 floor holes |
      | shell/right-t2-holes2 | open right, wall 2, 2 floor holes |
      | shell/right-t2-holes3 | open right, wall 2, 3 floor holes |
