# HUB75 Panel

Both original catalog representations at commit f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5 are retained. The purchased panel has fixed measured dimensions; no user parameters are introduced.

- Basic: the original 159.7 × 319.71 × 14.5 mm envelope, rotated into the cabinet frame.
- Detailed: all four rounded electronics bays, six mounting tubes, six reinforcement bosses, two locator pins, both side trims, three connector envelopes and four direction marks.
- Native Hole alternative: uses face-based drilling for reliefs, six counterbores and six final blind holes. The cylinder-cut control retains all 24 source bore removals in their original order. The native alternative combines each boss's two bores into one counterbore; it does not group or reorder overlapping supports.
- Tapered primitive: separate full detailed control rather than the original upper draft.

The housing and complete detailed models retain one component, with no child components. The geometry tests include independent per-body bounds and volumes, all 210 local material checks, pairwise overlap and native save/reopen with empty user parameter tables. The six blind cylindrical walls must match center, radius, Z=2–15 mm and full cylinder area before and after reopen. The saved native hole route must contain 18 Hole features, and the original draft routes must not contain lofts. The original source includes different colors for the housing and arrows; CBF exposes component-level color, so the detailed models use gray at component level. The original white marks remain separate solids, not separate child components. Per-body appearance equivalence is not asserted. Basic retains its original color.

See [reference](reference/README.md) for the independent source and calculations. Native runs are pending; no catalog or CBF code has changed.
