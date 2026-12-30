# Adding a test

1. Choose a family in cases/ or add a new family to cases/__init__.py.
2. Write a public CBF model with its final solid named model.
3. Calculate the expected result without using the library under test. Specify
   volume, bounds and local probes. Include untouched regions as negative controls.
4. Add its stable ID and intent to the corresponding Behave scenario outline.
5. Run the index tests, then run Behave in both CAD programs.
6. For a migrated test, record the old file, new case and differences in migration.md.
   Retain the old expectation where the API contract permits; document what remains untested.

Do not mask an incorrect model by accepting different expected geometry for each
backend. A documented difference in native body grouping is not a geometry difference.
Do not add xfail merely because the implementation fails. Keep the report readable,
and put detailed evidence in the individual case page.

For a failure or missing capability, follow [qualification_policy.md](qualification_policy.md).
Do not record an owner acceptance without an explicit decision reference.
