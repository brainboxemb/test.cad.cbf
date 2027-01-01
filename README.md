# CBF extended tests

Independent verification of [CBF](https://github.com/brainboxemb/lib.py.cad.cbf) in **both SolidCraft and MitCAD**. Tests use public CBF modeling functions and independently calculated geometry. No recorded CAD replies are reused.

A green Test workflow means the verification run completed, not that every CAD
scenario passed. Read the report for the individual test and comparison outcomes.

- [Results website](https://brainboxemb.github.io/test.cad.cbf/) (GitHub Pages)
- [Latest build results](https://github.com/brainboxemb/test.cad.cbf/tree/build/main)
- [Test families and scenarios](features/README.md) — standalone models and independent verification
- [User manual](docs/user_manual.md)
- [Design](docs/design.md)
- [Migration from CBPF](docs/migration.md)
- [Failure review and upstream issue links](docs/failure_review.md)
- [Verification findings](docs/findings.md)
- [Verification policy](docs/test_policy.md)
- [Public API coverage review](docs/api_coverage.md)
- [Capability inventory](verification/capabilities.json)
- [Independent reference calculations](docs/reference_calculations.md)
- [Adding tests](docs/agent_manual.md)
- [Native Hole pattern investigation](probes/hole_pattern/README.md) — separate CAD capability experiment for CBF issue #96

The library retains its own unit and integration tests. This suite focuses on combinations, topology and the actual location of selected edges.
