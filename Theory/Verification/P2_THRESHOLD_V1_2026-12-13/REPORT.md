# P2 threshold sampling at r0 = 1.5 — 13 December 2026

The follow-up reproduces the archived 2001-point threshold
0.675729926590. At the same 2001-point mesh, tightening the ODE
tolerance changes the result by 1.20e-9 absolute. At the tighter
tolerance, raising the mesh to 4001 points moves the threshold to
0.675670878375. The original size of the mismatch thus comes from
the output-time sampling of the peak in this test.

At 64,001 points the two ODE tolerances give 0.675668529313 and
0.675668529414. Each is enclosed by its own numerical opposite-sign
bracket of radius 1e-9 in amplitude, around the maximum on that mesh.
The 32,001-to-64,001-point change is about 1.30e-7 relative, above the
original 1e-8 target. Those numerical brackets do not enclose the
continuous-time maximum with validated integration and interpolation
error. At N=20 the ratio returns to 1 within 1e-8 in all cases.

The original 18/19 FAIL and its qualitative transient result remain
in force. The new receipt replays byte for byte. The initial
receipt predates the additional same-grid tolerance check.
The follow-up leaves a certified continuous peak and threshold
interval open. No gate or independent review status changes.

[Contract](CONTRACT.md) · [Receipt](receipt.json) ·
[Original sensitivity report](../P2_RELEASE_SENSITIVITY_REPORT_2026-10-01.md)
