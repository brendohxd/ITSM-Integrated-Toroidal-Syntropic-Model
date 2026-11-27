"""Deterministic receipt/provenance writer; contains no calculation formulas."""
from pathlib import Path
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[2]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(calculate,source,spec,parent,extra=()):
 ap=argparse.ArgumentParser();ap.add_argument('--out');ap.add_argument('--replay');args=ap.parse_args();assert bool(args.out)!=bool(args.replay)
 inherited=json.loads((ROOT/parent).read_text(encoding='utf-8'));pins=dict(inherited['source_pins'])
 for rel in [source,spec,parent,Path(__file__).relative_to(ROOT).as_posix(),*extra]:
  h=digest(ROOT/rel);assert rel not in pins or pins[rel]==h,rel;pins[rel]=h
 snap={}
 for rel,expected in pins.items():
  p=ROOT/rel;assert digest(p)==expected,rel;side=Path(str(p)+'.sha256')
  if not rel.endswith('.sha256'):assert side.read_text().split()[0]==expected,rel
  for q in (p,side) if side.exists() else (p,):snap[q]=(digest(q),q.stat().st_mtime_ns)
 checks,details=calculate();checks['all_input_bytes_sidecars_mtimes_preserved']=all((digest(p),p.stat().st_mtime_ns)==state for p,state in snap.items())
 data={'kind':Path(source).stem,'checks':[{'name':n,'passed':bool(v)} for n,v in checks.items()],'details':details,'source_pins':pins,'scope':'NECESSARY_JOINT_RECONSTRUCTION_COMPONENT','complete_ordinary_lift':'OPEN','full_cross_block':'OPEN','review_status':'DEFERRED','physics_pass':False,'gate_effect':'NONE'}
 body=(json.dumps(data,sort_keys=True,indent=2)+'\n').encode()
 if args.out:
  out=ROOT/args.out;out.mkdir(parents=True,exist_ok=False);p=out/'receipt.json';p.write_bytes(body);Path(str(p)+'.sha256').write_text(digest(p)+'\n')
 else:assert (ROOT/args.replay/'receipt.json').read_bytes()==body,'Immutable replay mismatch'
 failed=[n for n,v in checks.items() if not v];print(json.dumps({'checks':len(checks),'failed':failed,'details':details,'pins':len(pins),'physics_pass':False,'replay':bool(args.replay)}));assert not failed,failed
