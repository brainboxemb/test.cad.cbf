# Adding a test

Follow the test documentation convention in [CBF's testing guide](https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/tools/docs/testing.md).

1. Add an ordinary Python model in `cases/<family>/<case>/model.py`. Use the public CBF API and name the final solid `model`.
2. Calculate the expected result in the family's `verify.py`. It must not import CBF, generate model source or read the model to calculate its expectations. Write down the expected volume, bounds, local material and any required refusal.
3. Add the case ID and purpose to the corresponding Behave feature. Include `description`, applicable CBF rule references and notes where a result is not obvious.
4. Run the structure tests and deliberately select the changed case or family. Use both CAD programs to finish a model change; a single backend is useful while diagnosing its failure. Do not start the full suite for an isolated edit. See [running selected tests](user_manual.md).

Keep one verifier per family when the equations are shared. Do not copy the same verification code into every variant. Each model is directly loadable, without the test runner.

For migrated cases, record the old source, the changes and the checks not yet ported in [migration.md](migration.md). For findings and missing capabilities, follow [test_policy.md](test_policy.md). A documented limitation is not owner approval.

One CAD session serves all scenarios for that backend. Only restart when resetting the design fails. Do not start a program inside a model or verifier.

When adding a case, update cases/hierarchy.json. Group variants of a shared
shape and purpose; do not present them as independent designs. Prefer distinct
practical parts with several interacting operations over more size variants
unless a size boundary or specific failure warrants a new variant.

Keep any independent calculation or diagnostic script used to determine a
reference or explain a failure under the relevant family's reference/ folder.
Include a short README with the method, pinned dependencies, exact run command,
inputs, outputs and limits. Retain the source provenance and generated evidence
separately. Follow [reference calculations](reference_calculations.md); do not
leave the calculation that produced a test target only in a local scratch file.
