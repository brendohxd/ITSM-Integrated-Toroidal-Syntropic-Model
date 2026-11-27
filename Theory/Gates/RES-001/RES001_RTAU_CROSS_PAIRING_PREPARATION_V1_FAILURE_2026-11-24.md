# Preserved preparation V1 failure: checksum leaves

24 November 2026. Implementation failure only; no mathematical calculation
was run and no original source was changed.

The new preparation V1 required a companion `.sha256` for every pinned path,
including eight paths that were themselves pinned checksum files. It therefore
reported eight missing companions. Every affected checksum file exists and
its byte digest matches the inherited pin. This is not missing scientific data.

The owning coupled-regularity executable already treats checksum leaves as
first-class pinned artifacts: verify their own byte digest, require a companion
for non-checksum inputs, and preserve any companions that actually exist.
V2 follows that same rule. V1 code, its sidecar and failed receipt are preserved.
The frozen pairing contract and all scientific assumptions are unchanged.

Review DEFERRED; physics_pass=false; gate_effect=NONE. A successful corrected
preparation check establishes source readiness only, not the pending pairing.
