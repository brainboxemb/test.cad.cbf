Feature: Split and cut disconnected pieces
  Both retained legs must receive the holes and, when requested, the correct top chamfers.

  Scenario Outline: <intent>
    Given qualification case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And successful geometry must match the independent volume and bounds
    And every specified local material probe must match

    Examples:
      | case | intent |
      | split/offset0-positive-cut-first-raw | offset 0, positive, cut-first, raw |
      | split/offset0-positive-cut-first-chamfer | offset 0, positive, cut-first, chamfer |
      | split/offset0-positive-split-first-raw | offset 0, positive, split-first, raw |
      | split/offset0-positive-split-first-chamfer | offset 0, positive, split-first, chamfer |
      | split/offset0-negative-cut-first-raw | offset 0, negative, cut-first, raw |
      | split/offset0-negative-cut-first-chamfer | offset 0, negative, cut-first, chamfer |
      | split/offset0-negative-split-first-raw | offset 0, negative, split-first, raw |
      | split/offset0-negative-split-first-chamfer | offset 0, negative, split-first, chamfer |
      | split/offset5-positive-cut-first-raw | offset 5, positive, cut-first, raw |
      | split/offset5-positive-cut-first-chamfer | offset 5, positive, cut-first, chamfer |
      | split/offset5-positive-split-first-raw | offset 5, positive, split-first, raw |
      | split/offset5-positive-split-first-chamfer | offset 5, positive, split-first, chamfer |
      | split/offset5-negative-cut-first-raw | offset 5, negative, cut-first, raw |
      | split/offset5-negative-cut-first-chamfer | offset 5, negative, cut-first, chamfer |
      | split/offset5-negative-split-first-raw | offset 5, negative, split-first, raw |
      | split/offset5-negative-split-first-chamfer | offset 5, negative, split-first, chamfer |
      | split/offset10-positive-cut-first-raw | offset 10, positive, cut-first, raw |
      | split/offset10-positive-cut-first-chamfer | offset 10, positive, cut-first, chamfer |
      | split/offset10-positive-split-first-raw | offset 10, positive, split-first, raw |
      | split/offset10-positive-split-first-chamfer | offset 10, positive, split-first, chamfer |
      | split/offset10-negative-cut-first-raw | offset 10, negative, cut-first, raw |
      | split/offset10-negative-cut-first-chamfer | offset 10, negative, cut-first, chamfer |
      | split/offset10-negative-split-first-raw | offset 10, negative, split-first, raw |
      | split/offset10-negative-split-first-chamfer | offset 10, negative, split-first, chamfer |
