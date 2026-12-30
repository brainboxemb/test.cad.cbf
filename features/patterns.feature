Feature: Pattern, mirror and selective chamfer
  Only the selected row and end are chamfered, including after rotation.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Two identical rows are mirrored. The named row and rim alone receive a
    #   chamfer; the other row must stay sharp.
    # rules: [PATTERN-03, MIRROR-02]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | patterns/mirror-row2-row-top-z0 | 2 holes per row, row, top, rotation 0 |
      | patterns/mirror-row2-row-top-z90 | 2 holes per row, row, top, rotation 90 |
      | patterns/mirror-row2-image-top-z0 | 2 holes per row, image, top, rotation 0 |
      | patterns/mirror-row2-image-top-z90 | 2 holes per row, image, top, rotation 90 |
      | patterns/mirror-row2-row-bottom-z0 | 2 holes per row, row, bottom, rotation 0 |
      | patterns/mirror-row2-row-bottom-z90 | 2 holes per row, row, bottom, rotation 90 |
      | patterns/mirror-row2-image-bottom-z0 | 2 holes per row, image, bottom, rotation 0 |
      | patterns/mirror-row2-image-bottom-z90 | 2 holes per row, image, bottom, rotation 90 |
      | patterns/mirror-row3-row-top-z0 | 3 holes per row, row, top, rotation 0 |
      | patterns/mirror-row3-row-top-z90 | 3 holes per row, row, top, rotation 90 |
      | patterns/mirror-row3-image-top-z0 | 3 holes per row, image, top, rotation 0 |
      | patterns/mirror-row3-image-top-z90 | 3 holes per row, image, top, rotation 90 |
      | patterns/mirror-row3-row-bottom-z0 | 3 holes per row, row, bottom, rotation 0 |
      | patterns/mirror-row3-row-bottom-z90 | 3 holes per row, row, bottom, rotation 90 |
      | patterns/mirror-row3-image-bottom-z0 | 3 holes per row, image, bottom, rotation 0 |
      | patterns/mirror-row3-image-bottom-z90 | 3 holes per row, image, bottom, rotation 90 |
      | patterns/mirror-row4-row-top-z0 | 4 holes per row, row, top, rotation 0 |
      | patterns/mirror-row4-row-top-z90 | 4 holes per row, row, top, rotation 90 |
      | patterns/mirror-row4-image-top-z0 | 4 holes per row, image, top, rotation 0 |
      | patterns/mirror-row4-image-top-z90 | 4 holes per row, image, top, rotation 90 |
      | patterns/mirror-row4-row-bottom-z0 | 4 holes per row, row, bottom, rotation 0 |
      | patterns/mirror-row4-row-bottom-z90 | 4 holes per row, row, bottom, rotation 90 |
      | patterns/mirror-row4-image-bottom-z0 | 4 holes per row, image, bottom, rotation 0 |
      | patterns/mirror-row4-image-bottom-z90 | 4 holes per row, image, bottom, rotation 90 |
