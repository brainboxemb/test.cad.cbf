Feature: Original Acrylic Letter Clamp parts and assemblies
  Test all three original guide designs without changing the catalog.

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Check the original profile, guide clearances and all specified native
    #   radius and extension edits, or the pre-rounding frame intermediate.
    # rules: [FILLET-01, EDGE-04, CUT-01, FACE-01, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations

    Examples:
      | case | intent |
      | acrylic_letter/side-jaw | all edge rounds and original native edits |
      | acrylic_letter/side-frame-before-rounding | original X frame and side guides before final rounds |
      | acrylic_letter/side-frame | full frame and all final edge rounds |
      | acrylic_letter/letter-h | native text in the original font |
      | acrylic_letter/side-assembly | complete linked clamp and original edits |
      | acrylic_letter/vertical-bridge | original vertical bridge and all final rounds |
      | acrylic_letter/vertical-rail | inward entry and stop sockets, final rounds |
      | acrylic_letter/vertical-jaw | three teeth and native clearance edits |
      | acrylic_letter/top-frame | top frame |
      | acrylic_letter/top-jaw | top jaw |
      | acrylic_letter/top-assembly | top assembly |
      | acrylic_letter/top-frame-loft | top frame loft |
      | acrylic_letter/top-jaw-loft | top jaw loft |
      | acrylic_letter/vertical-assembly | vertical assembly |
      | acrylic_letter/top-assembly-loft | complete top guide with three fixed loft stations |
      | acrylic_letter/top-assembly-loft-pattern | complete top guide with editable loft features |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Reopen the saved native assembly, edit one existing parameter without
    #   replaying source, and reopen the changed assembly. Verify each part's
    #   placement, volume and pairwise interference in both saved states.
    # rules: [SAVE-01, PARAMETER-01, COMPONENT-02]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the nominal and edited assembly must survive native save and reopen

    Examples:
      | case | intent |
      | acrylic_letter/side-assembly-reopen | side guide assembly with changed rail extension |
      | acrylic_letter/vertical-assembly-reopen | inward insertion assembly with changed wall thickness |
      | acrylic_letter/top-assembly-reopen | top guide assembly with changed feature count |
      | acrylic_letter/top-assembly-loft-pattern-reopen | direct loft features and native count edit after reopen |

  @cad
  Scenario Outline: <intent>
    # ---
    # description: >-
    #   Repeat direct loft cuts or joins instead of a separately drafted body.
    #   All original geometry and count, ratio and land changes must match.
    # rules: [LOFT-01, PATTERN-07, PARAMETER-01]
    # ---
    Given test case "<case>"
    When the model is built by the selected CAD backend
    Then the build must have the expected outcome
    And the initial geometry and every native edit must match the independent expectations
    And the native pattern must repeat the specified features

    Examples:
      | case | intent |
      | acrylic_letter/top-frame-loft-pattern | repeat direct loft socket cuts |
      | acrylic_letter/top-jaw-loft-pattern | repeat direct loft key joins |
