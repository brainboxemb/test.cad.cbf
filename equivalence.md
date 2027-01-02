# Whole-shape comparisons

Independent OpenCascade boolean differences in both directions. Equal means the sum of material present in only one export is within its stated tolerance. This does not replace the analytic expectations or prove identical CAD history.

Blocked means a STEP export is missing; error means the independent comparison failed. Neither counts as a pass. Raw CAD scenario results are unchanged.

| Comparison | Left | Right | Result | Left only (mm³) | Right only (mm³) | Tolerance (mm³) |
| --- | --- | --- | --- | ---: | ---: | ---: |
| finished-row-pattern-vs-explicit | [solidcraft: model.step](feature_chains/nested-tooling-row-before/README.md) | [solidcraft: model.step](feature_chains/nested-tooling-row-explicit/README.md) | equal | 0 | 0 | 0.02 |
| finished-row-pattern-vs-explicit | [mitcad: model.step](feature_chains/nested-tooling-row-before/README.md) | [mitcad: model.step](feature_chains/nested-tooling-row-explicit/README.md) | equal | 0 | 0 | 0.02 |
| cut-row-pattern-vs-explicit | [solidcraft: model.step](feature_chains/nested-tooling-row-after/README.md) | [solidcraft: model.step](feature_chains/nested-tooling-row-explicit/README.md) | equal | 0 | 0 | 0.02 |
| cut-row-pattern-vs-explicit | [mitcad: model.step](feature_chains/nested-tooling-row-after/README.md) | [mitcad: model.step](feature_chains/nested-tooling-row-explicit/README.md) | equal | 0 | 0 | 0.02 |
| nested-pattern-vs-explicit | [solidcraft: model.step](feature_chains/nested-tooling-plate/README.md) | [solidcraft: model.step](feature_chains/nested-tooling-explicit/README.md) | equal | 0 | 0 | 0.02 |
| nested-pattern-vs-explicit | [mitcad: model.step](feature_chains/nested-tooling-plate/README.md) | [mitcad: model.step](feature_chains/nested-tooling-explicit/README.md) | equal | 0 | 0 | 0.02 |
| mirrored-rows-vs-explicit | [solidcraft: model.step](through_patterns/mirrored-rows/README.md) | [solidcraft: model.step](through_patterns/mirrored-rows-explicit/README.md) | equal | 0 | 0 | 0.02 |
| mirrored-rows-vs-explicit | [mitcad: model.step](through_patterns/mirrored-rows/README.md) | [mitcad: model.step](through_patterns/mirrored-rows-explicit/README.md) | equal | 0 | 0 | 0.02 |
| mirrored-finite-vs-explicit | [solidcraft: model.step](through_patterns/mirrored-rows-finite/README.md) | [solidcraft: model.step](through_patterns/mirrored-rows-explicit/README.md) | equal | 0 | 0 | 0.02 |
| mirrored-finite-vs-explicit | [mitcad: model.step](through_patterns/mirrored-rows-finite/README.md) | [mitcad: model.step](through_patterns/mirrored-rows-explicit/README.md) | equal | 0 | 0 | 0.02 |
| asymmetric-mirror-vs-explicit | [solidcraft: model.step](through_patterns/asymmetric-mirror/README.md) | [solidcraft: model.step](through_patterns/asymmetric-explicit/README.md) | equal | 0 | 0 | 0.02 |
| asymmetric-mirror-vs-explicit | [mitcad: model.step](through_patterns/asymmetric-mirror/README.md) | [mitcad: model.step](through_patterns/asymmetric-explicit/README.md) | equal | 0 | 0 | 0.02 |
| edited-six-bolt-flange-vs-fresh | [solidcraft: edit-01.step](feature_chains/counterbored-flange/README.md) | [solidcraft: model.step](feature_chains/counterbored-flange-fresh-six/README.md) | equal | 0 | 0 | 0.02 |
| edited-six-bolt-flange-vs-fresh | [mitcad: edit-01.step](feature_chains/counterbored-flange/README.md) | [mitcad: model.step](feature_chains/counterbored-flange-fresh-six/README.md) | equal | 0 | 0 | 0.02 |
| flange-return-to-start | [solidcraft: edit-04.step](feature_chains/counterbored-flange/README.md) | [solidcraft: model.step](feature_chains/counterbored-flange/README.md) | equal | 0 | 0 | 0.02 |
| flange-return-to-start | [mitcad: edit-04.step](feature_chains/counterbored-flange/README.md) | [mitcad: model.step](feature_chains/counterbored-flange/README.md) | equal | 0 | 0 | 0.02 |
| edited-four-row-heatsink-vs-fresh | [solidcraft: edit-01.step](feature_chains/pin-fin-heatsink/README.md) | [solidcraft: model.step](feature_chains/pin-fin-heatsink-fresh-four/README.md) | equal | 0 | 0 | 0.02 |
| edited-four-row-heatsink-vs-fresh | [mitcad: edit-01.step](feature_chains/pin-fin-heatsink/README.md) | [mitcad: model.step](feature_chains/pin-fin-heatsink-fresh-four/README.md) | equal | 0 | 0 | 0.02 |
| heatsink-return-to-start | [solidcraft: edit-03.step](feature_chains/pin-fin-heatsink/README.md) | [solidcraft: model.step](feature_chains/pin-fin-heatsink/README.md) | equal | 0 | 0 | 0.02 |
| heatsink-return-to-start | [mitcad: edit-03.step](feature_chains/pin-fin-heatsink/README.md) | [mitcad: model.step](feature_chains/pin-fin-heatsink/README.md) | equal | 0 | 0 | 0.02 |
| flange-cross-backend | [solidcraft: edit-01.step](feature_chains/counterbored-flange/README.md) | [mitcad: edit-01.step](feature_chains/counterbored-flange/README.md) | equal | 0 | 0 | 0.02 |
| heatsink-cross-backend | [solidcraft: edit-01.step](feature_chains/pin-fin-heatsink/README.md) | [mitcad: edit-01.step](feature_chains/pin-fin-heatsink/README.md) | equal | 0 | 0 | 0.02 |
| corner-bracket-fillet-production-reference | [solidcraft: model.step](corner_bracket/fillet/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/reference/production-reference.step) | equal | 0 | 0 | 0.05 |
| corner-bracket-fillet-production-reference | [mitcad: model.step](corner_bracket/fillet/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/reference/production-reference.step) | equal | 0 | 0 | 0.05 |
| corner-bracket-fillet-outline-production-reference | [solidcraft: model.step](corner_bracket/fillet-outline/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/reference/production-reference.step) | equal | 0 | 0 | 0.05 |
| corner-bracket-fillet-outline-production-reference | [mitcad: model.step](corner_bracket/fillet-outline/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/reference/production-reference.step) | equal | 0 | 0 | 0.05 |
| flex-bench-dog-flat-reference | [solidcraft: model.step](flex_bench_dog/flat/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog/reference/regular-logo-reference.step) | equal | 0 | 0 | 0.05 |
| flex-bench-dog-flat-reference | [mitcad: model.step](flex_bench_dog/flat/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog/reference/regular-logo-reference.step) | equal | 0 | 0 | 0.05 |
| flex-bench-dog-flat-revolved-reference | [solidcraft: model.step](flex_bench_dog/flat-revolved/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog/reference/regular-logo-reference.step) | blocked | - | - | 0.05 |
| flex-bench-dog-flat-revolved-reference | [mitcad: model.step](flex_bench_dog/flat-revolved/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog/reference/regular-logo-reference.step) | blocked | - | - | 0.05 |
| flex-bench-dog-rounded-before-vs-after | [solidcraft: model.step](flex_bench_dog/rounded-tool/README.md) | [solidcraft: model.step](flex_bench_dog/rounded-after-cut/README.md) | equal | 0 | 0 | 0.05 |
| flex-bench-dog-rounded-before-vs-after | [mitcad: model.step](flex_bench_dog/rounded-tool/README.md) | [mitcad: model.step](flex_bench_dog/rounded-after-cut/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-cross-backend | [solidcraft: model.step](mft_rail/insert/README.md) | [mitcad: model.step](mft_rail/insert/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-sharp-cross-backend | [solidcraft: model.step](mft_rail/insert-sharp/README.md) | [mitcad: model.step](mft_rail/insert-sharp/README.md) | equal | 0 | 0 | 0.05 |
| mft-corner-front-cross-backend | [solidcraft: model.step](mft_rail/corner-front/README.md) | [mitcad: model.step](mft_rail/corner-front/README.md) | equal | 0 | 0 | 0.05 |
| mft-corner-rear-cross-backend | [solidcraft: model.step](mft_rail/corner-rear/README.md) | [mitcad: model.step](mft_rail/corner-rear/README.md) | equal | 0 | 0 | 0.05 |
| mft-support-front-cross-backend | [solidcraft: model.step](mft_rail/support-front/README.md) | [mitcad: model.step](mft_rail/support-front/README.md) | equal | 0 | 0 | 0.05 |
| mft-support-rear-cross-backend | [solidcraft: model.step](mft_rail/support-rear/README.md) | [mitcad: model.step](mft_rail/support-rear/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-mirror-vs-explicit | [solidcraft: model.step](mft_rail/insert-mirrored/README.md) | [solidcraft: model.step](mft_rail/insert/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-mirror-vs-explicit | [mitcad: model.step](mft_rail/insert-mirrored/README.md) | [mitcad: model.step](mft_rail/insert/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-return-to-start | [solidcraft: model.step](mft_rail/insert/README.md) | [solidcraft: edit-06.step](mft_rail/insert/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-return-to-start | [mitcad: model.step](mft_rail/insert/README.md) | [mitcad: edit-06.step](mft_rail/insert/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-sharp-return-to-start | [solidcraft: model.step](mft_rail/insert-sharp/README.md) | [solidcraft: edit-04.step](mft_rail/insert-sharp/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-sharp-return-to-start | [mitcad: model.step](mft_rail/insert-sharp/README.md) | [mitcad: edit-04.step](mft_rail/insert-sharp/README.md) | equal | 0 | 0 | 0.05 |
| mft-corner-front-return-to-start | [solidcraft: model.step](mft_rail/corner-front/README.md) | [solidcraft: edit-08.step](mft_rail/corner-front/README.md) | equal | 0 | 0 | 0.05 |
| mft-corner-front-return-to-start | [mitcad: model.step](mft_rail/corner-front/README.md) | [mitcad: edit-08.step](mft_rail/corner-front/README.md) | equal | 0 | 0 | 0.05 |
| mft-corner-rear-return-to-start | [solidcraft: model.step](mft_rail/corner-rear/README.md) | [solidcraft: edit-08.step](mft_rail/corner-rear/README.md) | equal | 0 | 0 | 0.05 |
| mft-corner-rear-return-to-start | [mitcad: model.step](mft_rail/corner-rear/README.md) | [mitcad: edit-08.step](mft_rail/corner-rear/README.md) | equal | 0 | 0 | 0.05 |
| mft-support-front-return-to-start | [solidcraft: model.step](mft_rail/support-front/README.md) | [solidcraft: edit-08.step](mft_rail/support-front/README.md) | equal | 0 | 0 | 0.05 |
| mft-support-front-return-to-start | [mitcad: model.step](mft_rail/support-front/README.md) | [mitcad: edit-08.step](mft_rail/support-front/README.md) | equal | 0 | 0 | 0.05 |
| mft-support-rear-return-to-start | [solidcraft: model.step](mft_rail/support-rear/README.md) | [solidcraft: edit-08.step](mft_rail/support-rear/README.md) | equal | 0 | 0 | 0.05 |
| mft-support-rear-return-to-start | [mitcad: model.step](mft_rail/support-rear/README.md) | [mitcad: edit-08.step](mft_rail/support-rear/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-mirrored-return-to-start | [solidcraft: model.step](mft_rail/insert-mirrored/README.md) | [solidcraft: edit-06.step](mft_rail/insert-mirrored/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-mirrored-return-to-start | [mitcad: model.step](mft_rail/insert-mirrored/README.md) | [mitcad: edit-06.step](mft_rail/insert-mirrored/README.md) | equal | 0 | 0 | 0.05 |
| mft-insert-production-reference | [solidcraft: model.step](mft_rail/insert/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/reference/parts/rail_corner_insert/production-reference.step) | equal | 0 | 0 | 0.05 |
| mft-insert-production-reference | [mitcad: model.step](mft_rail/insert/README.md) | [Retained production STEP](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/reference/parts/rail_corner_insert/production-reference.step) | equal | 0 | 0 | 0.05 |
| shelf-tray-original-cross-backend | [solidcraft: model.step](bathroom_shelf/tray-original/README.md) | [mitcad: model.step](bathroom_shelf/tray-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-support-original-cross-backend | [solidcraft: model.step](bathroom_shelf/support-original/README.md) | [mitcad: model.step](bathroom_shelf/support-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-housing-original-cross-backend | [solidcraft: model.step](bathroom_shelf/housing-original/README.md) | [mitcad: model.step](bathroom_shelf/housing-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-cover-original-cross-backend | [solidcraft: model.step](bathroom_shelf/cover-original/README.md) | [mitcad: model.step](bathroom_shelf/cover-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-tray-api-cross-backend | [solidcraft: model.step](bathroom_shelf/tray-api/README.md) | [mitcad: model.step](bathroom_shelf/tray-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-support-api-cross-backend | [solidcraft: model.step](bathroom_shelf/support-api/README.md) | [mitcad: model.step](bathroom_shelf/support-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-housing-api-cross-backend | [solidcraft: model.step](bathroom_shelf/housing-api/README.md) | [mitcad: model.step](bathroom_shelf/housing-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-cover-api-cross-backend | [solidcraft: model.step](bathroom_shelf/cover-api/README.md) | [mitcad: model.step](bathroom_shelf/cover-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-guide-bolt-cross-backend | [solidcraft: model.step](bathroom_shelf/guide-bolt/README.md) | [mitcad: model.step](bathroom_shelf/guide-bolt/README.md) | equal | 0 | 0 | 0.1 |
| shelf-guide-sleeve-cross-backend | [solidcraft: model.step](bathroom_shelf/guide-sleeve/README.md) | [mitcad: model.step](bathroom_shelf/guide-sleeve/README.md) | equal | 0 | 0 | 0.1 |
| shelf-guide-washer-cross-backend | [solidcraft: model.step](bathroom_shelf/guide-washer/README.md) | [mitcad: model.step](bathroom_shelf/guide-washer/README.md) | equal | 0 | 0 | 0.1 |
| shelf-guide-nut-cross-backend | [solidcraft: model.step](bathroom_shelf/guide-nut/README.md) | [mitcad: model.step](bathroom_shelf/guide-nut/README.md) | equal | 0 | 0 | 0.1 |
| shelf-tray-original-return-to-start | [solidcraft: model.step](bathroom_shelf/tray-original/README.md) | [solidcraft: edit-08.step](bathroom_shelf/tray-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-tray-original-return-to-start | [mitcad: model.step](bathroom_shelf/tray-original/README.md) | [mitcad: edit-08.step](bathroom_shelf/tray-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-support-original-return-to-start | [solidcraft: model.step](bathroom_shelf/support-original/README.md) | [solidcraft: edit-02.step](bathroom_shelf/support-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-support-original-return-to-start | [mitcad: model.step](bathroom_shelf/support-original/README.md) | [mitcad: edit-02.step](bathroom_shelf/support-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-housing-original-return-to-start | [solidcraft: model.step](bathroom_shelf/housing-original/README.md) | [solidcraft: edit-02.step](bathroom_shelf/housing-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-housing-original-return-to-start | [mitcad: model.step](bathroom_shelf/housing-original/README.md) | [mitcad: edit-02.step](bathroom_shelf/housing-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-cover-original-return-to-start | [solidcraft: model.step](bathroom_shelf/cover-original/README.md) | [solidcraft: edit-04.step](bathroom_shelf/cover-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-cover-original-return-to-start | [mitcad: model.step](bathroom_shelf/cover-original/README.md) | [mitcad: edit-04.step](bathroom_shelf/cover-original/README.md) | equal | 0 | 0 | 0.1 |
| shelf-tray-api-return-to-start | [solidcraft: model.step](bathroom_shelf/tray-api/README.md) | [solidcraft: edit-08.step](bathroom_shelf/tray-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-tray-api-return-to-start | [mitcad: model.step](bathroom_shelf/tray-api/README.md) | [mitcad: edit-08.step](bathroom_shelf/tray-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-support-api-return-to-start | [solidcraft: model.step](bathroom_shelf/support-api/README.md) | [solidcraft: edit-02.step](bathroom_shelf/support-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-support-api-return-to-start | [mitcad: model.step](bathroom_shelf/support-api/README.md) | [mitcad: edit-02.step](bathroom_shelf/support-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-housing-api-return-to-start | [solidcraft: model.step](bathroom_shelf/housing-api/README.md) | [solidcraft: edit-02.step](bathroom_shelf/housing-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-housing-api-return-to-start | [mitcad: model.step](bathroom_shelf/housing-api/README.md) | [mitcad: edit-02.step](bathroom_shelf/housing-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-cover-api-return-to-start | [solidcraft: model.step](bathroom_shelf/cover-api/README.md) | [solidcraft: edit-04.step](bathroom_shelf/cover-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-cover-api-return-to-start | [mitcad: model.step](bathroom_shelf/cover-api/README.md) | [mitcad: edit-04.step](bathroom_shelf/cover-api/README.md) | equal | 0 | 0 | 0.1 |
| shelf-guide-sleeve-return-to-start | [solidcraft: model.step](bathroom_shelf/guide-sleeve/README.md) | [solidcraft: edit-02.step](bathroom_shelf/guide-sleeve/README.md) | equal | 0 | 0 | 0.1 |
| shelf-guide-sleeve-return-to-start | [mitcad: model.step](bathroom_shelf/guide-sleeve/README.md) | [mitcad: edit-02.step](bathroom_shelf/guide-sleeve/README.md) | equal | 0 | 0 | 0.1 |
| hub75-basic-cross-backend | [solidcraft: model.step](hub75_panel/basic/README.md) | [mitcad: model.step](hub75_panel/basic/README.md) | equal | 0 | 0 | 0.01 |
| hub75-housing-cross-backend | [solidcraft: model.step](hub75_panel/housing/README.md) | [mitcad: model.step](hub75_panel/housing/README.md) | equal | 0 | 0 | 0.05 |
| hub75-housing-native-holes-cross-backend | [solidcraft: model.step](hub75_panel/housing-native-holes/README.md) | [mitcad: model.step](hub75_panel/housing-native-holes/README.md) | equal | 0 | 0 | 0.05 |
| hub75-housing-native-hole-vs-cut | [solidcraft: model.step](hub75_panel/housing-native-holes/README.md) | [solidcraft: model.step](hub75_panel/housing/README.md) | equal | 0 | 0 | 0.05 |
| hub75-housing-native-hole-vs-cut | [mitcad: model.step](hub75_panel/housing-native-holes/README.md) | [mitcad: model.step](hub75_panel/housing/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-extrudes-cross-backend | [solidcraft: model.step](solidcraft_oracle/coaxial-extrudes/README.md) | [mitcad: model.step](solidcraft_oracle/coaxial-extrudes/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-extrudes-restore | [solidcraft: model.step](solidcraft_oracle/coaxial-extrudes/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/coaxial-extrudes/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-extrudes-restore | [mitcad: model.step](solidcraft_oracle/coaxial-extrudes/README.md) | [mitcad: edit-02.step](solidcraft_oracle/coaxial-extrudes/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-cylinders-cross-backend | [solidcraft: model.step](solidcraft_oracle/coaxial-cylinders/README.md) | [mitcad: model.step](solidcraft_oracle/coaxial-cylinders/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-cylinders-restore | [solidcraft: model.step](solidcraft_oracle/coaxial-cylinders/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/coaxial-cylinders/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-cylinders-restore | [mitcad: model.step](solidcraft_oracle/coaxial-cylinders/README.md) | [mitcad: edit-02.step](solidcraft_oracle/coaxial-cylinders/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-features-cross-backend | [solidcraft: model.step](solidcraft_oracle/overlapping-features/README.md) | [mitcad: model.step](solidcraft_oracle/overlapping-features/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-features-restore | [solidcraft: model.step](solidcraft_oracle/overlapping-features/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/overlapping-features/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-features-restore | [mitcad: model.step](solidcraft_oracle/overlapping-features/README.md) | [mitcad: edit-02.step](solidcraft_oracle/overlapping-features/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-explicit-cross-backend | [solidcraft: model.step](solidcraft_oracle/overlapping-explicit/README.md) | [mitcad: model.step](solidcraft_oracle/overlapping-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-explicit-restore | [solidcraft: model.step](solidcraft_oracle/overlapping-explicit/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/overlapping-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-explicit-restore | [mitcad: model.step](solidcraft_oracle/overlapping-explicit/README.md) | [mitcad: edit-02.step](solidcraft_oracle/overlapping-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-chamfer-then-fillet-cross-backend | [solidcraft: model.step](solidcraft_oracle/chamfer-then-fillet/README.md) | [mitcad: model.step](solidcraft_oracle/chamfer-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-chamfer-then-fillet-restore | [solidcraft: model.step](solidcraft_oracle/chamfer-then-fillet/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/chamfer-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-chamfer-then-fillet-restore | [mitcad: model.step](solidcraft_oracle/chamfer-then-fillet/README.md) | [mitcad: edit-02.step](solidcraft_oracle/chamfer-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-octagonal-then-fillet-cross-backend | [solidcraft: model.step](solidcraft_oracle/octagonal-then-fillet/README.md) | [mitcad: model.step](solidcraft_oracle/octagonal-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-octagonal-then-fillet-restore | [solidcraft: model.step](solidcraft_oracle/octagonal-then-fillet/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/octagonal-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-octagonal-then-fillet-restore | [mitcad: model.step](solidcraft_oracle/octagonal-then-fillet/README.md) | [mitcad: edit-02.step](solidcraft_oracle/octagonal-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-explicit-cross-backend | [solidcraft: model.step](solidcraft_oracle/lid-ribs-explicit/README.md) | [mitcad: model.step](solidcraft_oracle/lid-ribs-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-explicit-restore | [solidcraft: model.step](solidcraft_oracle/lid-ribs-explicit/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/lid-ribs-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-explicit-restore | [mitcad: model.step](solidcraft_oracle/lid-ribs-explicit/README.md) | [mitcad: edit-02.step](solidcraft_oracle/lid-ribs-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-patterned-cross-backend | [solidcraft: model.step](solidcraft_oracle/lid-ribs-patterned/README.md) | [mitcad: model.step](solidcraft_oracle/lid-ribs-patterned/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-patterned-restore | [solidcraft: model.step](solidcraft_oracle/lid-ribs-patterned/README.md) | [solidcraft: edit-02.step](solidcraft_oracle/lid-ribs-patterned/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-patterned-restore | [mitcad: model.step](solidcraft_oracle/lid-ribs-patterned/README.md) | [mitcad: edit-02.step](solidcraft_oracle/lid-ribs-patterned/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-extrudes-control | [solidcraft: model.step](solidcraft_oracle/coaxial-extrudes/README.md) | [solidcraft: model.step](solidcraft_oracle/coaxial-cylinders/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-coaxial-extrudes-control | [mitcad: model.step](solidcraft_oracle/coaxial-extrudes/README.md) | [mitcad: model.step](solidcraft_oracle/coaxial-cylinders/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-features-control | [solidcraft: model.step](solidcraft_oracle/overlapping-features/README.md) | [solidcraft: model.step](solidcraft_oracle/overlapping-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-overlapping-features-control | [mitcad: model.step](solidcraft_oracle/overlapping-features/README.md) | [mitcad: model.step](solidcraft_oracle/overlapping-explicit/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-chamfer-then-fillet-control | [solidcraft: model.step](solidcraft_oracle/chamfer-then-fillet/README.md) | [solidcraft: model.step](solidcraft_oracle/octagonal-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-chamfer-then-fillet-control | [mitcad: model.step](solidcraft_oracle/chamfer-then-fillet/README.md) | [mitcad: model.step](solidcraft_oracle/octagonal-then-fillet/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-explicit-control | [solidcraft: model.step](solidcraft_oracle/lid-ribs-explicit/README.md) | [solidcraft: model.step](solidcraft_oracle/lid-ribs-patterned/README.md) | equal | 0 | 0 | 0.05 |
| sc-oracle-lid-ribs-explicit-control | [mitcad: model.step](solidcraft_oracle/lid-ribs-explicit/README.md) | [mitcad: model.step](solidcraft_oracle/lid-ribs-patterned/README.md) | equal | 0 | 0 | 0.05 |
| guide-base-original-cross-backend | [solidcraft: model.step](guide_rail_square/base-original-fixed/README.md) | [mitcad: model.step](guide_rail_square/base-original-fixed/README.md) | equal | 0 | 0 | 0.05 |
| guide-base-original-restore | [solidcraft: model.step](guide_rail_square/base-original-fixed/README.md) | [solidcraft: edit-02.step](guide_rail_square/base-original-fixed/README.md) | equal | 0 | 0 | 0.05 |
| guide-base-original-restore | [mitcad: model.step](guide_rail_square/base-original-fixed/README.md) | [mitcad: edit-02.step](guide_rail_square/base-original-fixed/README.md) | equal | 0 | 0 | 0.05 |
| guide-jaw-original-cross-backend | [solidcraft: model.step](guide_rail_square/jaw-original-fixed/README.md) | [mitcad: model.step](guide_rail_square/jaw-original-fixed/README.md) | equal | 6.29266e-05 | 3.52169e-06 | 0.05 |
| guide-base-api-cross-backend | [solidcraft: model.step](guide_rail_square/base-api-fixed/README.md) | [mitcad: model.step](guide_rail_square/base-api-fixed/README.md) | equal | 0 | 0 | 0.05 |
| guide-base-api-restore | [solidcraft: model.step](guide_rail_square/base-api-fixed/README.md) | [solidcraft: edit-02.step](guide_rail_square/base-api-fixed/README.md) | equal | 0 | 0 | 0.05 |
| guide-base-api-restore | [mitcad: model.step](guide_rail_square/base-api-fixed/README.md) | [mitcad: edit-02.step](guide_rail_square/base-api-fixed/README.md) | equal | 0 | 0 | 0.05 |
| guide-jaw-api-cross-backend | [solidcraft: model.step](guide_rail_square/jaw-api-fixed/README.md) | [mitcad: model.step](guide_rail_square/jaw-api-fixed/README.md) | equal | 0 | 0 | 0.05 |
| pocket-floor-vs-outer-face | [solidcraft: model.step](upstream_regressions/pocket-floor-hole/README.md) | [solidcraft: model.step](upstream_regressions/pocket-floor-control/README.md) | equal | 0 | 0 | 0.02 |
| pocket-floor-vs-outer-face | [mitcad: model.step](upstream_regressions/pocket-floor-hole/README.md) | [mitcad: model.step](upstream_regressions/pocket-floor-control/README.md) | blocked | - | - | 0.02 |
| configuration-anchor-vs-parameter | [solidcraft: model.step](upstream_regressions/configuration-anchor/README.md) | [solidcraft: model.step](upstream_regressions/parameter-anchor-control/README.md) | equal | 0 | 0 | 0.02 |
| configuration-anchor-vs-parameter | [mitcad: model.step](upstream_regressions/configuration-anchor/README.md) | [mitcad: model.step](upstream_regressions/parameter-anchor-control/README.md) | equal | 0 | 0 | 0.02 |
| configuration-anchor-return | [solidcraft: model.step](upstream_regressions/configuration-anchor/README.md) | [solidcraft: edit-04.step](upstream_regressions/configuration-anchor/README.md) | equal | 0 | 0 | 0.02 |
| configuration-anchor-return | [mitcad: model.step](upstream_regressions/configuration-anchor/README.md) | [mitcad: edit-04.step](upstream_regressions/configuration-anchor/README.md) | equal | 0 | 0 | 0.02 |
| parameter-anchor-return | [solidcraft: model.step](upstream_regressions/parameter-anchor-control/README.md) | [solidcraft: edit-04.step](upstream_regressions/parameter-anchor-control/README.md) | equal | 0 | 0 | 0.02 |
| parameter-anchor-return | [mitcad: model.step](upstream_regressions/parameter-anchor-control/README.md) | [mitcad: edit-04.step](upstream_regressions/parameter-anchor-control/README.md) | equal | 0 | 0 | 0.02 |
| scaled-stock-vs-direct-dimensions | [solidcraft: model.step](api_geometry/scale-before-hole/README.md) | [solidcraft: model.step](api_geometry/scale-before-control/README.md) | equal | 0 | 0 | 0.02 |
| scaled-stock-vs-direct-dimensions | [mitcad: model.step](api_geometry/scale-before-hole/README.md) | [mitcad: model.step](api_geometry/scale-before-control/README.md) | equal | 0 | 0 | 0.02 |
| native-countersink-return | [solidcraft: model.step](api_geometry/native-countersink/README.md) | [solidcraft: edit-05.step](api_geometry/native-countersink/README.md) | equal | 0 | 0 | 0.02 |
| native-countersink-return | [mitcad: model.step](api_geometry/native-countersink/README.md) | [mitcad: edit-05.step](api_geometry/native-countersink/README.md) | equal | 0 | 0 | 0.02 |
| native-counterbore-return | [solidcraft: model.step](api_geometry/native-counterbore/README.md) | [solidcraft: edit-06.step](api_geometry/native-counterbore/README.md) | equal | 0 | 0 | 0.02 |
| native-counterbore-return | [mitcad: model.step](api_geometry/native-counterbore/README.md) | [mitcad: edit-06.step](api_geometry/native-counterbore/README.md) | equal | 0 | 0 | 0.02 |
| native-drill-point-return | [solidcraft: model.step](api_geometry/native-drill-point/README.md) | [solidcraft: edit-05.step](api_geometry/native-drill-point/README.md) | equal | 0 | 0 | 0.02 |
| native-drill-point-return | [mitcad: model.step](api_geometry/native-drill-point/README.md) | [mitcad: edit-05.step](api_geometry/native-drill-point/README.md) | equal | 0 | 0 | 0.02 |
| printer-compensation-return | [solidcraft: model.step](api_geometry/printer-compensation/README.md) | [solidcraft: edit-08.step](api_geometry/printer-compensation/README.md) | equal | 0 | 0 | 0.02 |
| printer-compensation-return | [mitcad: model.step](api_geometry/printer-compensation/README.md) | [mitcad: edit-08.step](api_geometry/printer-compensation/README.md) | equal | 0 | 0 | 0.02 |
