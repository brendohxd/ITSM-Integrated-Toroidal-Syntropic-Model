# A09.2 three-task immutable replay checkpoint

25 November 2026. Reproducibility/provenance only; review DEFERRED;
Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

All six versioned calculations replayed byte-identically against their own
frozen receipts. Each replay independently recomputed its calculation and
checked its input bytes/sidecars and source mtimes across the run.

| Package | Checks | Source pins | Receipt SHA-256 | Replay |
| --- | --- | --- | --- | --- |
| Other-action operator V2 | 34/34 | 541 | `3e39811a0760d3120a507b8b0281bf5c12bf44e50dd6082c06f376a74d093a72` | Byte-identical |
| Other-action analytic audit | 9/9 | 543 | `0e7a2f06fd5cae418e504c92fd60c20a5e070966bf03710959b49195a3f48ca8` | Byte-identical |
| Weak joint range V2 | 21/21 | 542 | `afaba2bf4f7cb7bac930b924f4b3797c9ca435189d3a3c02ac3adfd149c3b476` | Byte-identical |
| Weak joint range audit V2 | 10/10 | 544 | `662e88cf31a2004eac1c3be055e50aa1571ba38c693503f77f64f6be7120950a` | Byte-identical |
| Actual initial weak feedback | 9/9 | 545 | `96be54380539c82ce21994bc6dbddd1cffc8ffd7db9899cfaf42b64cc921aa7d` | Byte-identical |
| Initial feedback arithmetic audit | 11/11 | 547 | `162e11a0718eff5b42001289da11387f4171f05a0ef515d01efbe97b2b74f136` | Byte-identical |

The union contains 554 distinct pinned scientific source files. Scoped
documentation verification checks new links, sidecars, preserved mutable
preimages, receipt counts/holds and source-pin consistency. Check counts,
hashes and exact replay do not establish physical clearance.

Scientific owners: [actual operator](../Gates/RES-001/RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md),
[weak range](../Gates/RES-001/RES001_RTAU_WEAK_JOINT_RANGE_V2_REPORT_2026-11-25.md),
[actual initial estimate](../Gates/RES-001/RES001_RTAU_INITIAL_WEAK_FEEDBACK_V1_REPORT_2026-11-25.md).
The local audits are analytic/arithmetic controls, not independent full-action
implementations or external peer review. Failed V1 attempts remain preserved.

The initial compatible-range feedback is below 0.002156, with absorbed trace
gain below 2.621. Arbitrary-source existence, physical admission, the evolving
joint domain, full cross blocks, interactions/window and matching remain OPEN.
R-tau UNADOPTED; G1-G6 INCOMPLETE; MAT-001 BLOCKED; K_Q NOT_DERIVED;
V NOT_COMPUTED. HYP-T3-CEL-01 remains separately Open and supplied no input.
