# Working on the qualification suite

Read [docs/agent_manual.md](docs/agent_manual.md) and [docs/design.md](docs/design.md).
Use public CBF functions. Keep the model and its independent expectations in separate files.
Every case must have a Behave scenario and run in both CAD programs. Record any differences
from CBPF in docs/migration.md. Never change an expectation just to make a test pass.
Do not edit generated output branches.

Use checked-in model.py files, family verify.py and documented Behave scenarios.
Never generate CBF code in a test or restart a CAD program per case.
