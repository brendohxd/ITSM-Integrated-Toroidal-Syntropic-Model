"""Private QA and bulk mechanical index formatting, preserving original bytes."""
from pathlib import Path
import hashlib
import json
import sys

ROOT=Path(__file__).resolve().parents[2]
BASE='Analysis/MasterTests/outputs/'
DEST=ROOT/(BASE+'r4c1_cusp3_evolution_attempt_01')
AUDIT=ROOT/(BASE+'r4c1_cusp3_evolution_independent_audit_attempt_01')
REPORT='Theory/Gates/RES-001/RES001_R4C1_CUSP3_EVOLUTION_V1_REPORT_2026-10-16.md'
REPORT_SHA='af0878a2d20c48d9a99189940952ef8714f68bd0f99dc2ae09ecb056d05cd186'
SHA=lambda b:hashlib.sha256(b).hexdigest()
READ=lambda p:json.loads(p.read_bytes())
TARGETS=[('Theory/Core/ITSM_Recovery_Execution_Queue.md','227cc8b63d279fe1e61d28f1c076c9d60549a4d10f2ef7c5e66f672a52774e1b'),
 ('Theory/Verification/ITSM_RULE9_DEFERRED_REVIEW_REGISTER.md','7e39d036629e0019c84325e7f6f35c988a4365d2365e94f48235ea974365c611')]


def qa():
    d=READ(DEST/'summary.json');a=READ(AUDIT/'verification.json')
    assert d['passed']==d['total']==421 and all(c['passed'] for c in d['checks'])
    assert a['passed']==a['total']==430 and all(c['passed'] for c in a['checks'])
    assert d['case_count']==18 and not d['canary_only']
    assert not d['physics_pass'] and not d['stage2_complete'] and not d['stage3_entered']
    assert d['review_status']=='DEFERRED' and not d['Rule9_cleared']
    assert not d['continuous_time_certified_error'] and not d['infinite_mode_remainder_bound']
    assert SHA((DEST/'summary.json').read_bytes())=='b9f8e6b17bf3cfaf01fac6ea1f400e645c36a21585c4d56c3b47f8c64c998fad'
    assert SHA((AUDIT/'verification.json').read_bytes())=='c2ab368b122e694d6c37b06df595c45d3ff147e5b54b611973ca6ca844c4485d'
    for name,h in d['source_sha256'].items():
        p=ROOT/name;assert SHA(p.read_bytes())==h,name
        side=Path(str(p)+'.sha256')
        if side.exists():assert side.read_text().split()[0].lower()==h,name
        else:assert name in d['inherited_sidecars_absent'],name
    for folder in (DEST,AUDIT):
        for p in folder.glob('*.json'):
            assert Path(str(p)+'.sha256').read_bytes()==(SHA(p.read_bytes())+'  '+p.name+'\n').encode(),str(p)
    records=READ(DEST/'trajectories.json')['runs']
    assert len(records)==18
    assert len({(r['family'],r['eta_exact'],r['method']) for r in records})==18
    for i,r in enumerate(records,1):
        assert READ(DEST/('case_'+str(i).zfill(2)+'.json'))==r
        assert len(r['states_scaled'])==21 and all(len(z)==96 for z in r['states_scaled'])
        assert len(r['diagnostics'])==22
        assert all(q['regular'] for q in r['diagnostics'])
        for n,tol in [('full22_residual',1e-9),('source_Ward',1e-9),('independent_lapse_drift',1e-8),('charge_value',1e-7),('charge_derivative',1e-7)]:
            assert max(q[n] for q in r['diagnostics'])<=tol,(i,n)
    for name,expected in a['source_sha256'].items():assert SHA((ROOT/name).read_bytes())==expected,name
    p=ROOT/REPORT
    assert SHA(p.read_bytes())==REPORT_SHA
    assert Path(str(p)+'.sha256').read_text().split()[0]==REPORT_SHA
    for logfile in ('output-664c83a43eab487aaa14f33b4af48e0c.txt','output-cb783681f6234f0b9a5479395497bf34.txt'):
        assert 'READ_ONLY_REPLAY_EXACT' in (ROOT/'.local/itsm-context'/logfile).read_text()
    print(json.dumps(dict(read_only_QA='PASS',source_pins=len(d['source_sha256']),
        source_metadata_records=d['source_metadata_preserved'],all18_cases=True,all396_node_root_probes=True,
        primary_checks=421,separate_local_audit_checks=430,replay_receipts_verified=True,
        independent_Rule9_review=False,physics_pass=False)))


def append():
    # Mechanical append to the two living indexes only. Never normalize old
    # CRLF bytes or refresh any frozen evidence digest.
    backup=ROOT/'.local/itsm-context/cusp3_evolution_index_backup_20261016'
    if backup.exists():raise FileExistsError('Preserve existing pre-append backup')
    summary=READ(DEST/'summary.json');work=[]
    for name,h in TARGETS:
        assert name not in summary['source_sha256'],'Index unexpectedly frozen'
        p=ROOT/name;side=Path(str(p)+'.sha256');old=p.read_bytes()
        assert SHA(old)==h and side.read_text().split()[0].lower()==h,name
        work.append((p,side,old,side.read_bytes(),h))
    backup.mkdir(parents=True,exist_ok=False)
    for p,side,old,oldside,h in work:
        for filename,body in ((p.name,old),(side.name,oldside)):
            with (backup/filename).open('xb') as f:f.write(body)
    block='''

### 16 October 2026 - Cusp3 mean/first-even evolution V1

R9-MT1-CUSP3-EVOLUTION-V1. Conditional research; review DEFERRED.
Owning report: `Theory/Gates/RES-001/RES001_R4C1_CUSP3_EVOLUTION_V1_REPORT_2026-10-16.md`.
Report SHAaf0878a2d20c48d9a99189940952ef8714f68bd0f99dc2ae09ecb056d05cd186.
421/421 primary controls;430/430 separate local source/current-audit controls;
both exact read-only replays passed.18 fresh integrations: three families x
three eta values x DOP853/Radau on registered coordinate t[0,0.05]. Mean and
first even output only; complete required lower odd1,3 sources for these
outputs by exact perturbative mode selection, not full-field closure.
396 case-time node/root probes. No charge reset or slow-graph projection.
Independent lapse drift and conserved mean charges pass; scaled two-method
state mismatch <=3.102854253031432e-9. Preserve366 source pins/729 metadata
records; three inherited absent sidecars remain unverified. Old evidence and
retarded/nonmonotonic observations unchanged. Counts are not physical clearance
or independent Rule9 review; the separate program is a local audit only.

Substantive blockers NONE_WITHIN_STATED_SAMPLED_RETAINED_MODE_SCOPE.
PROCEED_PROVISIONALLY_WITHIN_RETAINED_MODE_SCOPE. Next bounded physical
question: constrained finite-k energy and quartic characteristics, before
physical interaction-window inference. All-order preparation/remainder,
certified continuous evolution/full-field mode control, physical stability/
window, healthy GR/local gravity and genuine microscopic matter-residue plus
nonlinear-force matching remain substantive. No physical family GO.
Inherit CUSP3 initial-jet V2, initial-charge V4, homogeneous kinetic V3,
fixed-charge retarded V3, charge/domain V5, generic WWR/evolving reduction,
G3N4 force coverage and all transitive deferred review dependencies.
Stage1 complete only registered linear B1 scope; Stage2 INCOMPLETE;
Stage3 NOT_ENTERED; Tests1-3 HOLD_SUBSTANTIVE; MAT-001 BLOCKED;
UVIR-003 IN_PROGRESS; K_Q NOT_DERIVED; V NOT_COMPUTED; Stage4A CLOSED;
TOP-X4 UNCHANGED; physics_pass=false; gate_effect=NONE; Rule9_cleared=false.
Native goal remains paused. No publication, manuscript/PDF, website, vault,
runtime/security/provider change, commit or push included.
'''
    results=[]
    for p,side,old,oldside,h in work:
        addition=block+f'Pre-append original: {len(old)} bytes; SHA{h}.\n'
        addition+='Original byte prefix and old sidecar retained privately; only living index digest refreshed.\n'
        with p.open('ab') as f:f.write(addition.encode())
        new=p.read_bytes();assert new[:len(old)]==old
        digest=SHA(new);side.write_bytes((digest+'  '+p.name+'\n').encode())
        results.append(dict(path=p.relative_to(ROOT).as_posix(),old_bytes=len(old),old_sha256=h,
                            new_sha256=digest,original_prefix_preserved=True))
    body=(json.dumps(dict(index_append_only=results),sort_keys=True,indent=2)+'\n').encode()
    with (backup/'append_receipt.json').open('xb') as f:f.write(body)
    print(body.decode())


qa()
if '--append-indexes' in sys.argv:
    append()
    qa()
