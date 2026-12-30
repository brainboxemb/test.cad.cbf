Feature: Practical composite parts and assemblies
  Combine several operations in actual engineering parts instead of varying a simple shape.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the complete part or assembly, including local material around
    #   holes, thin walls, interfaces and finished edges.
    # rules: [REVOLVE-01, LOFT-01, SHELL-01, EDGE-04, THROUGH-02, PATTERN-03, COMPONENT-02]
    # ---
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | composite_models/bolted-flange | bolted flange |
      | composite_models/vent-plate | vent plate |
      | composite_models/slotted-mounting-link | slotted mounting link |
      | composite_models/electronics-enclosure | electronics enclosure |
      | composite_models/flanged-duct | flanged duct |
      | composite_models/angle-bracket | angle bracket |
      | composite_models/fixture-assembly | fixture assembly |
