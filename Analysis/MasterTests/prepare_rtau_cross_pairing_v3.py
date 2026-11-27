"""Source-integrity preparation only; performs no new symbolic derivation."""
from pathlib import Path
import argparse,hashlib,json,subprocess,re

ROOT=Path(__file__).resolve().parents[2]
SELF=Path(__file__).relative_to(ROOT).as_posix()
GATE='Theory/Gates/RES-001/'
PARENT='Analysis/MasterTests/outputs/rtau_coupled_regularity_audit_v2_20261119/receipt.json'
PARENT_HASH='6b432a8781afe3bb9773b017c03be4a98f76c63acbbe549558bb8b1ae3886790'
OWNER=GATE+'RES001_RTAU_COUPLED_REGULARITY_V2_REPORT_2026-11-19.md'
CONTRACT=GATE+'RES001_RTAU_ORDINARY_QUARTIC_PAIRING_V1_CONTRACT_2026-11-24.md'
HYPOTHESIS='Theory/Core/ITSM_T3_CELESTIAL_HYPOTHESIS_V1_2026-11-24.md'
EXTRA=['Analysis/MasterTests/prepare_rtau_cross_pairing_v1.py','Analysis/MasterTests/outputs/rtau_cross_pairing_preparation_v1_20261124/receipt.json',GATE+'RES001_RTAU_CROSS_PAIRING_PREPARATION_V1_FAILURE_2026-11-24.md','Analysis/MasterTests/prepare_rtau_cross_pairing_v2.py','Analysis/MasterTests/outputs/rtau_cross_pairing_preparation_v2_20261124/receipt.json',GATE+'RES001_RTAU_CROSS_PAIRING_PREPARATION_V2_FAILURE_2026-11-24.md',SELF,PARENT,OWNER,CONTRACT,HYPOTHESIS,'AGENTS.md',
 'Theory/Core/ITSM_Master_Research_Plan.md','Theory/Core/ITSM_RULE9_DEFERRED_REVIEW_POLICY.md',
 GATE+'RES001_RTAU_ORDINARY_WARD_ENERGY_V4_REPORT_2026-11-04.md',
 GATE+'RES001_RTAU_ACTUAL_FORCE_PAIR_V2_REPORT_2026-11-05.md',
 GATE+'RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md',
 GATE+'RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md',
 'Analysis/MasterTests/r4c1_canonical_density_factory_v1.py',
 'Analysis/MasterTests/r4c1_clock_density_operator_factory_v1.py']

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def encode(data):return (json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def native(*args):
 p=subprocess.run(['git',*args],cwd=ROOT,capture_output=True)
 return p.returncode,p.stdout.decode(errors='replace').strip(),p.stderr.decode(errors='replace').strip()

def calculate():
 parent_path=ROOT/PARENT
 assert digest(parent_path)==PARENT_HASH,'Parent receipt differs from the owning report'
 parent=json.loads(parent_path.read_text(encoding='utf-8'))
 inherited=dict(parent['source_pins']);pins=dict(inherited);problems=[]
 for rel in EXTRA:
  path=ROOT/rel
  if not path.is_file():problems.append({'path':rel,'error':'missing required preparation input'});continue
  actual=digest(path)
  if rel in pins and actual!=pins[rel]:problems.append({'path':rel,'error':'inherited digest mismatch'})
  else:pins[rel]=actual
 snapshot={}
 for rel,expected in sorted(pins.items()):
  path=ROOT/rel;sidecar=Path(str(path)+'.sha256')
  if not path.is_file():
   problems.append({'path':rel,'error':'missing source'});continue
  actual=digest(path)
  if actual!=expected:problems.append({'path':rel,'error':'source bytes differ','expected':expected,'actual':actual})
  if not rel.endswith('.sha256'):
   if not sidecar.is_file():problems.append({'path':rel,'error':'missing source sidecar'})
   else:
    tokens=sidecar.read_text(encoding='utf-8').split()
    if not tokens or tokens[0].lower()!=expected:problems.append({'path':rel,'error':'sidecar declaration differs'})
  for item in (path,sidecar) if sidecar.exists() else (path,):snapshot[item]=(digest(item),item.stat().st_mtime_ns)
 checks=parent.get('checks',[])
 upstream_failed=[x.get('name') for x in checks if x.get('passed') is False]
 upstream_unknown=[x.get('name') for x in checks if not isinstance(x.get('passed'),bool)]
 rc,head,error=native('rev-parse','HEAD');assert rc==0,error
 rc,index_path,error=native('rev-parse','--git-path','index');assert rc==0,error
 index=Path(index_path);index=index if index.is_absolute() else ROOT/index
 index_hash=digest(index)
 rc,stage,error=native('ls-files','--stage','--',OWNER);assert rc==0,error
 owner_in_head=native('cat-file','-e','HEAD:'+OWNER)[0]==0
 later=[]
 for path in (ROOT/GATE).glob('*REPORT*2026-11-2*.md'):
  if 'RTAU' in path.name and re.search(r'(ORDINARY|CROSS|PAIRING|WARD|REGULARITY)',path.name):later.append(path.relative_to(ROOT).as_posix())
 unchanged=all((digest(p),p.stat().st_mtime_ns)==state for p,state in snapshot.items())
 same_index=digest(index)==index_hash and native('rev-parse','HEAD')[1]==head
 return {'kind':'RTAU_ORDINARY_QUARTIC_PAIRING_PREPARATION_V3',
  'preparation_only':True,'mathematical_derivation':'NOT_RUN','actual_pairing_comparison':'OPEN',
  'reasoning_confirmation':'HIGH_REQUIRED_NOT_YET_CONFIRMED',
  'inherited_pin_count':len(inherited),'source_pins':pins,'pinned_files':len(pins),
  'checks':[
   {'name':'parent_receipt_matches_owning_report','passed':digest(parent_path)==PARENT_HASH},
   {'name':'source_bytes_and_sidecars_match','passed':not problems},
   {'name':'upstream_recorded_checks_have_no_failed_unknown','passed':bool(checks) and not upstream_failed and not upstream_unknown},
   {'name':'source_bytes_sidecars_mtimes_preserved','passed':unchanged},
   {'name':'native_head_and_index_preserved','passed':same_index},
   {'name':'no_later_named_Rtau_cross_Ward_owner_found','passed':not later}],
  'source_problems':problems,'upstream_recorded_checks':{'total':len(checks),'failed':upstream_failed,'unknown':upstream_unknown,'rerun':False},
  'native_checkout':{'head':head,'owner_in_index':bool(stage),'owner_in_HEAD':owner_in_head,'index_sha256':index_hash,'scope':'WORKING_FILES_NOT_ASSUMED_IDENTICAL_TO_NATIVE_HEAD'},
  'later_named_owner_candidates':later,'hypothesis_status':'OPEN_SEPARATE_NOT_AN_A09_ASSUMPTION',
  'Rtau_adopted':False,'review_status':'DEFERRED','Rule9_cleared':False,
  'physics_pass':False,'gate_effect':'NONE','MAT001':'BLOCKED','K_Q':'NOT_DERIVED','V':'NOT_COMPUTED'}

def main():
 p=argparse.ArgumentParser();p.add_argument('--out');p.add_argument('--replay');a=p.parse_args()
 if bool(a.out)==bool(a.replay):p.error('Choose exactly one fresh --out or --replay directory')
 result=calculate();body=encode(result)
 if a.out:
  target=ROOT/a.out;target.mkdir(parents=True,exist_ok=False)
  file=target/'receipt.json';file.write_bytes(body);Path(str(file)+'.sha256').write_text(hashlib.sha256(body).hexdigest()+'\n',encoding='utf-8')
 else:
  file=ROOT/a.replay/'receipt.json';assert file.read_bytes()==body,'Immutable preparation replay mismatch'
 failed=[x['name'] for x in result['checks'] if not x['passed']]
 print(json.dumps({'validation':'FAIL_PREPARATION' if failed else 'PASS_SOURCE_PREPARATION_ONLY','pins':result['pinned_files'],'inherited_pins':result['inherited_pin_count'],'failed':failed,'source_problems':result['source_problems'],'native_checkout':result['native_checkout'],'derivation':'NOT_RUN','physics_pass':False,'replay':bool(a.replay)}))
 if failed:raise SystemExit(1)

if __name__=='__main__':main()
