# Preserved planar follow-through V1 implementation failures

25 November 2026. Neither failed attempt is a passing calculation.

The other-action V1 stops in the first direct normalized-variation comparison:
mpmath point-context multiplication attempts to coerce a finite-width interval.
V2 explicitly casts the declared beta to the interval context in that operation;
equations, fixture data and tolerances are unchanged. It adds progress messages.
The V1 error log is .local/itsm-context/output-745d780509e04b19809dc8aeb743f196.txt.

The weak-range V1 passes 20/21 controls; its constant-kernel matrix assertion
uses structural equality on unsimplified rational expressions. V2 tests the
entrywise cancelled exact residual instead. Its failed receipt is preserved at
Analysis/MasterTests/outputs/rtau_weak_joint_range_v1_20261125/receipt.json;
the log is .local/itsm-context/output-3150a9eb069548d489d8ef018b51549e.txt.

V2 files pin these failed sources/receipts and this note. No physical conclusion
is changed by fixing arithmetic contexts or symbolic equality. Review DEFERRED;
physics_pass=false; gate_effect=NONE.
