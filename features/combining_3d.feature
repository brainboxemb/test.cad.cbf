Feature: 3D boolean combinations
  Every independently partitioned rectangular cell must have the expected material.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Partition all three axes at box boundaries. Check the center of every
    #   rectangular cell, not just total volume.
    # rules: [JOIN, CUT-01, CUT-02, CUT-03, CUT-04, INTER]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | combining_3d/layout-1-sequence-01 | a + b + c / layout 1 |
      | combining_3d/layout-1-sequence-02 | (a + b) - c / layout 1 |
      | combining_3d/layout-1-sequence-03 | (a - b) + c / layout 1 |
      | combining_3d/layout-1-sequence-04 | a - (b + c) / layout 1 |
      | combining_3d/layout-1-sequence-05 | a - (b - c) / layout 1 |
      | combining_3d/layout-1-sequence-06 | (a + b) & c / layout 1 |
      | combining_3d/layout-1-sequence-07 | (a & b) + c / layout 1 |
      | combining_3d/layout-1-sequence-08 | (a & b) - c / layout 1 |
      | combining_3d/layout-1-sequence-09 | a & (b + c) / layout 1 |
      | combining_3d/layout-1-sequence-10 | a & (b - c) / layout 1 |
      | combining_3d/layout-1-sequence-11 | (a - b) & c / layout 1 |
      | combining_3d/layout-1-sequence-12 | a & b & c / layout 1 |
      | combining_3d/layout-1-sequence-13 | (a + b) - (c + d) / layout 1 |
      | combining_3d/layout-1-sequence-14 | (a - b) & (c + d) / layout 1 |
      | combining_3d/layout-1-sequence-15 | (a + b) & (c + d) / layout 1 |
      | combining_3d/layout-1-sequence-16 | (a - b) + (c - d) / layout 1 |
      | combining_3d/layout-2-sequence-01 | a + b + c / layout 2 |
      | combining_3d/layout-2-sequence-02 | (a + b) - c / layout 2 |
      | combining_3d/layout-2-sequence-03 | (a - b) + c / layout 2 |
      | combining_3d/layout-2-sequence-04 | a - (b + c) / layout 2 |
      | combining_3d/layout-2-sequence-05 | a - (b - c) / layout 2 |
      | combining_3d/layout-2-sequence-06 | (a + b) & c / layout 2 |
      | combining_3d/layout-2-sequence-07 | (a & b) + c / layout 2 |
      | combining_3d/layout-2-sequence-08 | (a & b) - c / layout 2 |
      | combining_3d/layout-2-sequence-09 | a & (b + c) / layout 2 |
      | combining_3d/layout-2-sequence-10 | a & (b - c) / layout 2 |
      | combining_3d/layout-2-sequence-11 | (a - b) & c / layout 2 |
      | combining_3d/layout-2-sequence-12 | a & b & c / layout 2 |
      | combining_3d/layout-2-sequence-13 | (a + b) - (c + d) / layout 2 |
      | combining_3d/layout-2-sequence-14 | (a - b) & (c + d) / layout 2 |
      | combining_3d/layout-2-sequence-15 | (a + b) & (c + d) / layout 2 |
      | combining_3d/layout-2-sequence-16 | (a - b) + (c - d) / layout 2 |
      | combining_3d/layout-3-sequence-01 | a + b + c / layout 3 |
      | combining_3d/layout-3-sequence-02 | (a + b) - c / layout 3 |
      | combining_3d/layout-3-sequence-03 | (a - b) + c / layout 3 |
      | combining_3d/layout-3-sequence-04 | a - (b + c) / layout 3 |
      | combining_3d/layout-3-sequence-05 | a - (b - c) / layout 3 |
      | combining_3d/layout-3-sequence-06 | (a + b) & c / layout 3 |
      | combining_3d/layout-3-sequence-07 | (a & b) + c / layout 3 |
      | combining_3d/layout-3-sequence-08 | (a & b) - c / layout 3 |
      | combining_3d/layout-3-sequence-09 | a & (b + c) / layout 3 |
      | combining_3d/layout-3-sequence-10 | a & (b - c) / layout 3 |
      | combining_3d/layout-3-sequence-11 | (a - b) & c / layout 3 |
      | combining_3d/layout-3-sequence-12 | a & b & c / layout 3 |
      | combining_3d/layout-3-sequence-13 | (a + b) - (c + d) / layout 3 |
      | combining_3d/layout-3-sequence-14 | (a - b) & (c + d) / layout 3 |
      | combining_3d/layout-3-sequence-15 | (a + b) & (c + d) / layout 3 |
      | combining_3d/layout-3-sequence-16 | (a - b) + (c - d) / layout 3 |
