import sys,subprocess
from fractions import Fraction as F
from math import isqrt
H1=[[0,22270,22098,16637,9248,8908,8636],[22270,0,21488,11397,15138,20698,13746],[22098,21488,0,10795,14450,13430,20066],[16637,11397,10795,0,7395,11135,11049],[9248,15138,14450,7395,0,5780,5916],[8908,20698,13430,11135,5780,0,10744],[8636,13746,20066,11049,5916,10744,0]]
H2=[[0,66810,66555,66294,49928,41238,40290],[66810,0,32385,64464,32258,25908,52020],[66555,32385,0,34191,16637,33147,33405],[66294,64464,34191,0,34322,53244,26724],[49928,32258,16637,34322,0,20066,20698],[41238,25908,33147,53244,20066,0,32232],[40290,52020,33405,26724,20698,32232,0]]
def sq(f): return f>=0 and f.denominator==1 and isqrt(f.numerator)**2==f.numerator
def run(name,D,o,p,q):
    assert all(D[i][j]==D[j][i] for i in range(7) for j in range(7))
    d1,d2,d12=D[o][p],D[o][q],D[p][q]; u=d1*d1+d2*d2-d12*d12; K=4*d1*d1*d2*d2-u*u
    v=isqrt(K//2002); assert 2002*v*v==K
    z2=F(v,2*d1); x2=F(u,2*d1); pts=[]
    for i in range(7):
        x=F(d1*d1+D[o][i]**2-D[p][i]**2,2*d1); w=F(d2*d2+D[o][i]**2-D[q][i]**2,2); pts.append((x,(w-x*x2)/(2002*z2)))
    dist=lambda A,B:(A[0]-B[0])**2+2002*(A[1]-B[1])**2
    assert all(dist(pts[i],pts[j])==D[i][j]**2 for i in range(7) for j in range(7))   # table is a real configuration
    r=subprocess.run(['./sift',str(d1),str(d2),str(d12)],capture_output=True,text=True); print(name,'base',(o,p,q),r.stderr.strip(),flush=True)
    three=set(); full=set()
    for L in r.stdout.split('\n'):
        if not L: continue
        k1,k2=map(int,L.split()); a=d1*d1-k1*k1;b=2*k1;C=2*d1*d1*(d2*d2-k2*k2)-u*a;E=2*d1*d1*2*k2-u*b
        A2=K*(b*b-4*d1*d1)+E*E; H=K*a*b+C*E; A0=K*a*a+C*C
        if A2==0:
            if H==0: assert A0!=0,'degenerate cell'; continue
            R=[F(-A0,2*H)]
        else:
            q2=H*H-A2*A0
            if q2<0 or isqrt(q2)**2!=q2: continue
            s=isqrt(q2); R=[F(-H+s,A2),F(-H-s,A2)]
        for t in R:
            if t.denominator!=1 or t<0 or t<k1 or t<k2: continue
            X=(F(a+b*t,2*d1),F(C+E*t,2*d1*2002*v))
            assert dist(X,pts[o])==t*t and dist(X,pts[p])==(t-k1)**2 and dist(X,pts[q])==(t-k2)**2
            three.add(X)
            if all(sq(dist(X,Y)) for Y in pts): full.add(X)
    print('   points at whole distance from the 3 base vertices:',len(three),'| from all 7:',len(full),'| the 7 vertices themselves:',full==set(pts),flush=True)
    # planted check: dropping one vertex from the test must still recover it
W=sys.argv[1]
if W=='1': run('H1',H1,4,5,6); run('H1',H1,0,6,5)
else: run('H2',H2,4,2,5)
