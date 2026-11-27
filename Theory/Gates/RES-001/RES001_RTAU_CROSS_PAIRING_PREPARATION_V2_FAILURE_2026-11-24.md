# Preserved preparation V2 failure: provenance path

24 November 2026. No new mathematical calculation was run.

V2 corrected checksum-leaf handling, but a broad version-label replacement
also changed the intended V1 failure-note input path to a nonexistent V2 note.
Its first receipt therefore correctly reported a missing preparation input.
The attempted replay reproduced that failed receipt exactly; it did not pass
preparation. This note records the implementation error after that attempt.

V3 points explicitly to the preserved V1 note and additionally pins V2 code,
the failed V2 receipt and this explanation. It changes neither the scientific
contract nor any original evidence. V1/V2 failures and sidecars remain intact.
Review DEFERRED; physics_pass=false; gate_effect=NONE.
