"""Raw periodic regulator dependency, not the full reduced cross block."""
from pathlib import Path
import argparse,json,hashlib,importlib.util
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
SELF=Path(__file__).relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_REGULATOR_MIXED_PAIRING_V1_SPEC_2026-11-24.md'
PARENT='Analysis/MasterTests/outputs/rtau_cross_pairing_preparation_v3_20261124/receipt.json'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def calculate():
 z,e,t=s.symbols('z e t',real=True);b,beta=s.symbols('b beta',real=True)
 v,a,psi,chi,sig,u=[s.Function(n)(z) for n in ['v','a','psi','chi','sigma','u']]
 D=lambda f:s.diff(f,z)
 ve=v*(1+e*sig);ae=a+e*u;pt=psi+t*chi;N=s.exp(-beta*pt)
 Le=D(ae*D(pt))/ve;Ze=-Le
 raw=b*N*ve*Ze**2/2-b*N*ae*D(Ze)*D(pt)-b*ae*Ze*D(N)*D(pt)
 red=-b*N*ve*Le**2/2
 checks={}
 checks['raw_minus_reduced_is_exact_periodic_divergence']=s.simplify(raw-red+b*D(N*ae*Ze*D(pt)))==0
 direct=s.diff(red,e,t).subs({e:0,t:0})
 L=D(a*D(psi))/v;Lc=D(a*D(chi))/v;Lh=D(u*D(psi))/v-sig*L;Lhc=D(u*D(chi))/v-sig*Lc
 formula=-b*s.exp(-beta*psi)*v*(sig*(L*Lc-beta*chi*L**2/2)+Lh*Lc+L*Lhc-beta*chi*L*Lh)
 checks['generic_direct_mixed_variation_matches_density_formula']=s.simplify(direct-formula)==0
 checks['regulator_coupling_off']=s.simplify(formula.subs(b,0))==0
 checks['constant_clock_control_at_beta_zero']=s.simplify(formula.subs(chi,s.Integer(1)).doit().subs(beta,0))==0
 # Exact Laurent/Fourier fixture; beta=0 is a diagnostic lapse control only.
 x=s.symbols('x',nonzero=True);I=s.I;Q=s.Rational
 E=lambda f:s.cancel(s.expand(f));Dx=lambda f:E(I*x*s.diff(f,x))
 mean=lambda f:E(sum(term for term in s.Add.make_args(s.expand(E(f))) if term.as_powers_dict().get(x,0)==0))
 f=(x+x**-1)/20;G=s.Matrix([[2,2*f],[2*f,3+2*f*f]]);m=s.Matrix([Q(1,7),-Q(1,9)]);c=Q(3,2)
 h=(G+m*m.T/c).row_join(m).col_join(m.T.row_join(s.Matrix([[c]])))
 hi=h.inv();eta=1+(x-x**-1)/(14*I);k=(G*eta).row_join(s.zeros(2,1)).col_join(s.zeros(1,3))
 sigma=E(s.trace(hi*k)/2);kap=E(hi[2,2]);dk=E(-(hi*k*hi)[2,2]);vol=3;aa=E(vol*kap);uu=E(vol*(sigma*kap+dk))
 checks['nonconformal_mixed_modulus_metric_determinant']=E(h.det()-9)==0 and m!=s.zeros(2,1)
 checks['actual_metric_volume_and_inverse_variations']=E(sigma-eta)==0 and E(uu-2*eta)==0
 ps=(x+x**-1)/10+(x*x-x**-2)/(22*I);ch=1+(x*x+x**-2)/26
 lf=Dx(aa*Dx(ps))/vol;lc=Dx(aa*Dx(ch))/vol;lh=E(Dx(uu*Dx(ps))/vol-sigma*lf);lhc=E(Dx(uu*Dx(ch))/vol-sigma*lc)
 paired=mean(-vol*(sigma*lf*lc+lh*lc+lf*lhc));correction=mean(-vol*lh*lc)
 checks['omitted_auxiliary_feedback_is_detected']=correction!=0
 checks['omitted_volume_variation_is_detected']=mean(vol*sigma*lf*lc)!=0
 checks['metric_inverse_variation_is_not_zero']=dk!=0
 checks['nonzero_mean_fixture_retained']=mean(ch)==1 and mean(eta)==1
 return checks,{'paired_beta0_b1':str(paired),'auxiliary_feedback_pairing':str(correction),'fixture':'OFF_SHELL_DIAGNOSTIC_NOT_ADMITTED_BACKGROUND'}
def run(calculation,extra):
 ap=argparse.ArgumentParser();ap.add_argument('--out');ap.add_argument('--replay');args=ap.parse_args()
 assert bool(args.out)!=bool(args.replay)
 parent=json.loads((ROOT/PARENT).read_text());pins=dict(parent['source_pins'])
 for rel in [PARENT,SPEC,SELF]+extra:pins[rel]=digest(ROOT/rel)
 snap={}
 for rel,expected in pins.items():
  p=ROOT/rel;assert digest(p)==expected,rel
  side=Path(str(p)+'.sha256')
  if not rel.endswith('.sha256'):assert side.read_text().split()[0]==expected,rel
  for q in (p,side) if side.exists() else (p,):snap[q]=(digest(q),q.stat().st_mtime_ns)
 checks,details=calculation();checks['all_input_bytes_sidecars_mtimes_preserved']=all((digest(p),p.stat().st_mtime_ns)==state for p,state in snap.items())
 data={'kind':Path(__file__).stem,'checks':[{'name':n,'passed':bool(v)} for n,v in checks.items()],'details':details,'source_pins':pins,'scope':'RAW_REGULATOR_COMPONENT_ONLY','full_cross_block':'OPEN','review_status':'DEFERRED','physics_pass':False,'gate_effect':'NONE'}
 body=(json.dumps(data,sort_keys=True,indent=2)+'\n').encode()
 if args.out:
  out=ROOT/args.out;out.mkdir(parents=True,exist_ok=False);p=out/'receipt.json';p.write_bytes(body);Path(str(p)+'.sha256').write_text(hashlib.sha256(body).hexdigest()+'\n')
 else:assert (ROOT/args.replay/'receipt.json').read_bytes()==body,'Immutable replay mismatch'
 failed=[n for n,v in checks.items() if not v];print(json.dumps({'checks':len(checks),'failed':failed,'details':details,'pins':len(pins),'physics_pass':False,'replay':bool(args.replay)}));assert not failed,failed
if __name__=='__main__':run(calculate,[])
