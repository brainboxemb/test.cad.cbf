Feature: Select the correct edge of equal holes
  Only the named rim changes; all other rims and hole centers retain the specified material.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Four equal bores make wrong edge selections invisible to volume alone. Check
    #   both ends of all holes, including rotated cases.
    # rules: [EDGE-04]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | edges/r3-hole-1-top-chamfer-z0 | hole 1, top, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-1-top-chamfer-z90 | hole 1, top, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-1-top-fillet-z0 | hole 1, top, fillet, radius 3, rotation 0 |
      | edges/r3-hole-1-top-fillet-z90 | hole 1, top, fillet, radius 3, rotation 90 |
      | edges/r3-hole-1-bottom-chamfer-z0 | hole 1, bottom, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-1-bottom-chamfer-z90 | hole 1, bottom, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-1-bottom-fillet-z0 | hole 1, bottom, fillet, radius 3, rotation 0 |
      | edges/r3-hole-1-bottom-fillet-z90 | hole 1, bottom, fillet, radius 3, rotation 90 |
      | edges/r3-hole-2-top-chamfer-z0 | hole 2, top, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-2-top-chamfer-z90 | hole 2, top, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-2-top-fillet-z0 | hole 2, top, fillet, radius 3, rotation 0 |
      | edges/r3-hole-2-top-fillet-z90 | hole 2, top, fillet, radius 3, rotation 90 |
      | edges/r3-hole-2-bottom-chamfer-z0 | hole 2, bottom, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-2-bottom-chamfer-z90 | hole 2, bottom, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-2-bottom-fillet-z0 | hole 2, bottom, fillet, radius 3, rotation 0 |
      | edges/r3-hole-2-bottom-fillet-z90 | hole 2, bottom, fillet, radius 3, rotation 90 |
      | edges/r3-hole-3-top-chamfer-z0 | hole 3, top, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-3-top-chamfer-z90 | hole 3, top, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-3-top-fillet-z0 | hole 3, top, fillet, radius 3, rotation 0 |
      | edges/r3-hole-3-top-fillet-z90 | hole 3, top, fillet, radius 3, rotation 90 |
      | edges/r3-hole-3-bottom-chamfer-z0 | hole 3, bottom, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-3-bottom-chamfer-z90 | hole 3, bottom, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-3-bottom-fillet-z0 | hole 3, bottom, fillet, radius 3, rotation 0 |
      | edges/r3-hole-3-bottom-fillet-z90 | hole 3, bottom, fillet, radius 3, rotation 90 |
      | edges/r3-hole-4-top-chamfer-z0 | hole 4, top, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-4-top-chamfer-z90 | hole 4, top, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-4-top-fillet-z0 | hole 4, top, fillet, radius 3, rotation 0 |
      | edges/r3-hole-4-top-fillet-z90 | hole 4, top, fillet, radius 3, rotation 90 |
      | edges/r3-hole-4-bottom-chamfer-z0 | hole 4, bottom, chamfer, radius 3, rotation 0 |
      | edges/r3-hole-4-bottom-chamfer-z90 | hole 4, bottom, chamfer, radius 3, rotation 90 |
      | edges/r3-hole-4-bottom-fillet-z0 | hole 4, bottom, fillet, radius 3, rotation 0 |
      | edges/r3-hole-4-bottom-fillet-z90 | hole 4, bottom, fillet, radius 3, rotation 90 |
      | edges/r4-hole-1-top-chamfer-z0 | hole 1, top, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-1-top-chamfer-z90 | hole 1, top, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-1-top-fillet-z0 | hole 1, top, fillet, radius 4, rotation 0 |
      | edges/r4-hole-1-top-fillet-z90 | hole 1, top, fillet, radius 4, rotation 90 |
      | edges/r4-hole-1-bottom-chamfer-z0 | hole 1, bottom, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-1-bottom-chamfer-z90 | hole 1, bottom, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-1-bottom-fillet-z0 | hole 1, bottom, fillet, radius 4, rotation 0 |
      | edges/r4-hole-1-bottom-fillet-z90 | hole 1, bottom, fillet, radius 4, rotation 90 |
      | edges/r4-hole-2-top-chamfer-z0 | hole 2, top, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-2-top-chamfer-z90 | hole 2, top, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-2-top-fillet-z0 | hole 2, top, fillet, radius 4, rotation 0 |
      | edges/r4-hole-2-top-fillet-z90 | hole 2, top, fillet, radius 4, rotation 90 |
      | edges/r4-hole-2-bottom-chamfer-z0 | hole 2, bottom, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-2-bottom-chamfer-z90 | hole 2, bottom, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-2-bottom-fillet-z0 | hole 2, bottom, fillet, radius 4, rotation 0 |
      | edges/r4-hole-2-bottom-fillet-z90 | hole 2, bottom, fillet, radius 4, rotation 90 |
      | edges/r4-hole-3-top-chamfer-z0 | hole 3, top, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-3-top-chamfer-z90 | hole 3, top, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-3-top-fillet-z0 | hole 3, top, fillet, radius 4, rotation 0 |
      | edges/r4-hole-3-top-fillet-z90 | hole 3, top, fillet, radius 4, rotation 90 |
      | edges/r4-hole-3-bottom-chamfer-z0 | hole 3, bottom, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-3-bottom-chamfer-z90 | hole 3, bottom, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-3-bottom-fillet-z0 | hole 3, bottom, fillet, radius 4, rotation 0 |
      | edges/r4-hole-3-bottom-fillet-z90 | hole 3, bottom, fillet, radius 4, rotation 90 |
      | edges/r4-hole-4-top-chamfer-z0 | hole 4, top, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-4-top-chamfer-z90 | hole 4, top, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-4-top-fillet-z0 | hole 4, top, fillet, radius 4, rotation 0 |
      | edges/r4-hole-4-top-fillet-z90 | hole 4, top, fillet, radius 4, rotation 90 |
      | edges/r4-hole-4-bottom-chamfer-z0 | hole 4, bottom, chamfer, radius 4, rotation 0 |
      | edges/r4-hole-4-bottom-chamfer-z90 | hole 4, bottom, chamfer, radius 4, rotation 90 |
      | edges/r4-hole-4-bottom-fillet-z0 | hole 4, bottom, fillet, radius 4, rotation 0 |
      | edges/r4-hole-4-bottom-fillet-z90 | hole 4, bottom, fillet, radius 4, rotation 90 |
