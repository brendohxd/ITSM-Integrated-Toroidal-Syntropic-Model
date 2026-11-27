"""Isolated other-sector action expression; never mutates the parent engine."""
from pathlib import Path
from types import SimpleNamespace, MethodType
import ast
import copy
import mpmath as mp

ROOT=Path(__file__).resolve().parents[2]


def build(env):
    mixed=env['env']['env']; original=mixed['action']; backend=mixed['backend']
    tree=ast.parse((ROOT/backend.ORIGINAL).read_text(encoding='utf-8-sig'))
    body=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='body')
    removed=[]
    kept=[]
    for node in body.body:
        name=node.targets[0].id if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) else None
        if name in ('gp','gz','Y'):
            removed.append(name)
            continue
        if name in ('force','reg'):
            removed.append(name)
            node.value=ast.Constant(0)
        kept.append(node)
    assert set(removed)=={'gp','gz','Y','force','reg'}
    body.body=kept
    namespace=dict(original.body.body.__globals__)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[body],type_ignores=[])),'<isolated-other-sector-body>','exec'),namespace)
    module=SimpleNamespace(**vars(original.body));module.body=namespace['body']
    core=copy.copy(original.core);core.body=module
    weak=ast.parse((ROOT/backend.WEAK).read_text())
    cls=next(x for x in weak.body if isinstance(x,ast.ClassDef) and x.name=='WeakAction')
    fn=next(x for x in cls.body if isinstance(x,ast.FunctionDef) and x.name=='density')
    temp=next(x for x in fn.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='temporal' for t in x.targets))
    temp.value=ast.Constant(0)
    scope={'mp':mp,'HM':mixed['hm']}
    exec(compile(ast.fix_missing_locations(ast.Module(body=[fn],type_ignores=[])),'<isolated-other-sector-density>','exec'),scope)
    density=MethodType(scope['density'],core)
    clock=env['env'];D=env['D'];j=clock['j'];beta=env['beta']
    def evaluate(y,raw=False):
        if raw:
            n=j.exp(-beta*y[12]);y=y+[n,-beta*n*y[40]]
        return density(clock['lifted']([D.var(x,i) for i,x in enumerate(y)],raw))[0]
    return evaluate, {'original_body':original.body.body,'isolated_body':module.body,
                      'removed':removed,'body_ast':ast.dump(body,include_attributes=False)}


def coefficients(env,y,L):
    J,D=env['J'],env['D'];grad=env['gradient']
    q,d,v,S,Sz=y[:14],y[28:42],y[14:28],y[42:45],y[45:48]
    pi=[grad(L,14+i) for i in range(14)]
    qq=[D.var(t,i) for i,t in enumerate(q)]
    dd=[D.var(t,14+i) for i,t in enumerate(d)]
    pp=[D.var(t,28+i) for i,t in enumerate(pi)]
    n,vol,gamma,K,flux=env['geometry'](qq,dd)
    exact=env['env']['env']['exact']['MP2']
    MP2=mp.iv.mpf(int(exact.p))/int(exact.q)
    F=n*gamma*sum((K[i][2]*pp[6+i] for i in range(3)),D(J(0)))-n*MP2*flux/2
    part=lambda k:F.g.get(k,J(0))
    rv=[a-b for a,b in zip(v,env['lie'](q,d,S,Sz))]
    measure=(n*vol).c
    I=L.c.c[0]-sum((pi[i].c[0]*rv[i].c[0] for i in range(12)),mp.iv.mpf(0))-F.c.c[1]
    Sigma=I/measure.c[0]
    C0=[];C1=[];C2=[];D0=[];D1=[]
    logM=[K[0][0]/2,K[0][1],K[0][2],K[1][1]/2,K[1][2],K[2][2]/2]+[D(J(0))]*6+[-env['beta']*D(J(1)),D(J(0))]
    for i in range(14):
        basis=[J(int(i==k)) for k in range(14)]
        T=env['lie'](basis,[J(0)]*14,S,Sz)
        raw0=grad(L,i).c[0]+sum((pi[k].c[0]*T[k].c[0] for k in range(12)),mp.iv.mpf(0))-part(i).c[1]
        C0.append(raw0/measure.c[0]-Sigma*logM[i].c.c[0])
        C1.append((grad(L,28+i).c[0]+S[2].c[0]*pi[i].c[0]-part(i).c[0]-part(14+i).c[1])/measure.c[0])
        C2.append(-part(14+i).c[0]/measure.c[0])
        D0.append((-rv[i].c[0]-part(28+i).c[1])/measure.c[0] if i<12 else mp.iv.mpf(0))
        D1.append(-part(28+i).c[0]/measure.c[0] if i<12 else mp.iv.mpf(0))
    return dict(C0=C0,C1=C1,C2=C2,D0=D0,D1=D1,F=F,pi=pi,normal_rates=rv,measure=measure,I=I,Sigma=Sigma,MP2=MP2)
