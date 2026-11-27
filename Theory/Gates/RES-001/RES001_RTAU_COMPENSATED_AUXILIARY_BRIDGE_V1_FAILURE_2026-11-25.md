# Compensated auxiliary bridge V1 assertion failure

25 November 2026. Preserve V1 source, sidecar, receipt and failure log.

Ten of eleven controls pass. The omission control compares an expanded
polynomial directly with a factored expression using SymPy structural ==.
The expressions print as -C*M*Z*b-M*R*Z*b and -M*Z*b*(C+R);
expanding their difference gives exactly zero. This is a comparison bug,
not evidence against the cancellation identity. V1 is not a passing receipt.

V2 changes that assertion to test the expanded difference against zero and
requires the omitted-response residual to be a nonzero polynomial. Equations,
background assumptions, inputs and all other checks remain unchanged.
It also pins this note and the failed V1 artifacts. Review remains DEFERRED;
physics_pass=false; gate_effect=NONE.

Failure output: `.local/itsm-context/output-c5d5518b5a6744ee9e9b5ae67af0e055.txt`.
Failed receipt: `Analysis/MasterTests/outputs/rtau_compensated_auxiliary_bridge_v1_20261125/receipt.json`.
