# Independent bathroom shelf references

The original expected YAML is retained at catalog commit f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5; see sources.json for exact source blobs. The reference construction and replay compare complete solids, not just simplified test coupons. The candidate section uses geometric offset equations and independent planar wire rounding; the original profiles retain their original selective radii. CadQuery is a separate development dependency (requirements-reference.txt).

Run from the repository root:

```sh
python -m cases.bathroom_shelf.reference.replay
```

The report is written under build/reference/bathroom_shelf. The calculation does not call CBF or rewrite expected values. The hardware placements in assembly.expected.yml are retained for the later full assembly test.
