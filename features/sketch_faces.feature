Feature: Named sketch faces after booleans
  Only the corner between the chosen segment faces is modified.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   An extruded named outline gains a hole and post. Check the selected corner
    #   and all three untouched corners after booleans and rotation.
    # rules: [FACE-01, EDGE-01]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | sketch_faces/h5-sw-chamfer-z0 | height 5, sw, chamfer, rotation 0 |
      | sketch_faces/h5-sw-chamfer-z90 | height 5, sw, chamfer, rotation 90 |
      | sketch_faces/h5-sw-fillet-z0 | height 5, sw, fillet, rotation 0 |
      | sketch_faces/h5-sw-fillet-z90 | height 5, sw, fillet, rotation 90 |
      | sketch_faces/h5-se-chamfer-z0 | height 5, se, chamfer, rotation 0 |
      | sketch_faces/h5-se-chamfer-z90 | height 5, se, chamfer, rotation 90 |
      | sketch_faces/h5-se-fillet-z0 | height 5, se, fillet, rotation 0 |
      | sketch_faces/h5-se-fillet-z90 | height 5, se, fillet, rotation 90 |
      | sketch_faces/h5-ne-chamfer-z0 | height 5, ne, chamfer, rotation 0 |
      | sketch_faces/h5-ne-chamfer-z90 | height 5, ne, chamfer, rotation 90 |
      | sketch_faces/h5-ne-fillet-z0 | height 5, ne, fillet, rotation 0 |
      | sketch_faces/h5-ne-fillet-z90 | height 5, ne, fillet, rotation 90 |
      | sketch_faces/h5-nw-chamfer-z0 | height 5, nw, chamfer, rotation 0 |
      | sketch_faces/h5-nw-chamfer-z90 | height 5, nw, chamfer, rotation 90 |
      | sketch_faces/h5-nw-fillet-z0 | height 5, nw, fillet, rotation 0 |
      | sketch_faces/h5-nw-fillet-z90 | height 5, nw, fillet, rotation 90 |
      | sketch_faces/h10-sw-chamfer-z0 | height 10, sw, chamfer, rotation 0 |
      | sketch_faces/h10-sw-chamfer-z90 | height 10, sw, chamfer, rotation 90 |
      | sketch_faces/h10-sw-fillet-z0 | height 10, sw, fillet, rotation 0 |
      | sketch_faces/h10-sw-fillet-z90 | height 10, sw, fillet, rotation 90 |
      | sketch_faces/h10-se-chamfer-z0 | height 10, se, chamfer, rotation 0 |
      | sketch_faces/h10-se-chamfer-z90 | height 10, se, chamfer, rotation 90 |
      | sketch_faces/h10-se-fillet-z0 | height 10, se, fillet, rotation 0 |
      | sketch_faces/h10-se-fillet-z90 | height 10, se, fillet, rotation 90 |
      | sketch_faces/h10-ne-chamfer-z0 | height 10, ne, chamfer, rotation 0 |
      | sketch_faces/h10-ne-chamfer-z90 | height 10, ne, chamfer, rotation 90 |
      | sketch_faces/h10-ne-fillet-z0 | height 10, ne, fillet, rotation 0 |
      | sketch_faces/h10-ne-fillet-z90 | height 10, ne, fillet, rotation 90 |
      | sketch_faces/h10-nw-chamfer-z0 | height 10, nw, chamfer, rotation 0 |
      | sketch_faces/h10-nw-chamfer-z90 | height 10, nw, chamfer, rotation 90 |
      | sketch_faces/h10-nw-fillet-z0 | height 10, nw, fillet, rotation 0 |
      | sketch_faces/h10-nw-fillet-z90 | height 10, nw, fillet, rotation 90 |
