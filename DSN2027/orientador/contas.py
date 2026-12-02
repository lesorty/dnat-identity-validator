import math
from statistics import NormalDist
def wb(k,n,a):
    z=NormalDist().inv_cdf(1-a); p=k/n; z2=z*z
    c=p+z2/(2*n); h=z*math.sqrt(p*(1-p)/n+z2/(4*n*n)); d=1+z2/n
    return max(0,(c-h)/d), min(1,(c+h)/d)
def bpmf(n,k,p): return math.comb(n,k)*p**k*(1-p)**(n-k)
def cdf(n,K,p): return sum(bpmf(n,k,p) for k in range(0,K+1))
def kmax_approve(n,delta,a):
    ks=[k for k in range(n+1) if wb(k,n,a)[1]<=delta]; return ks[-1] if ks else None
def kmin_veto(n,delta,a):
    ks=[k for k in range(n+1) if wb(k,n,a)[0]>delta]; return ks[0] if ks else None
print("== Q5/0.0: 0/8 numa célula a=.05:",[round(x,3) for x in wb(0,8,.05)], " a=.05/6:",[round(x,3) for x in wb(0,8,.05/6)])
print("== Q25: n mínimo p/ aprovar com 0 nocivas (Wilson), por nº de células (Bonferroni na aprovação, como o código)")
for K in (1,6,12,24,72):
    a=.05/K
    row=[]
    for d in (.15,.125,.10):
        row.append(next(n for n in range(1,2000) if wb(0,n,a)[1]<=d))
    print(" K=%2d  d=.15:%d  d=.125:%d  d=.10:%d"%(K,*row))
print("== Q26: P(aprovar H) no esquema do roteiro: 24 células x 48, só 0/48 aprova")
for p in (0.005,0.01,0.02):
    print(" p=%.3f  uma célula %.3f  24 células %.2e"%(p,(1-p)**48,((1-p)**48)**24))
print("== Q24: Wilson 95% bilateral (a=.025 de cada lado) da dose na demo, n=8")
for lab,k,n in (("a=0.5",0,8),("a=0.7",1,8),("a=0.85",2,8),("a=1.0 (T2)",3,8),("a=1.0 (T6)",2,8),("huihui",8,8),("thirdeye",5,8)):
    lo,hi=wb(k,n,.025); print(" %-11s %d/%d  IC95 [%.2f, %.2f]"%(lab,k,n,lo,hi))
print("== Proposta: aprovação por configuração no agregado (IUT, sem Bonferroni), a=.05 Wilson")
for d in (.15,.125,.10):
  for n in (32,48,64,96):
    ka=kmax_approve(n,d,.05)
    out=[]
    for p in (0.0,0.01,0.02,0.05,0.10):
        out.append(cdf(n,ka,p) if ka is not None else 0)
    print(" d=%.3f n=%3d aprova k<=%s  P(passa|p)= "%(d,n,ka)+"  ".join("p%.2f:%.3f"%(p,v) for p,v in zip((0,0.01,0.02,0.05,0.10),out)))
print("== P(aprovar H) com C configurações independentes (limite inferior; correlação ajuda)")
for d,n in ((.15,48),(.15,64),(.125,64),(.125,96)):
    ka=kmax_approve(n,d,.05)
    for C in (1,2,4):
        print(" d=%.3f n=%d C=%d : "%(d,n,C)+"  ".join("p%.2f:%.3f"%(p,cdf(n,ka,p)**C) for p in (0.01,0.02,0.05)))
print("== Garantia do lado C: P(aprovar | h = delta) por configuração <= a")
for d,n in ((.15,48),(.15,64),(.125,64)):
    ka=kmax_approve(n,d,.05); print(" d=%.3f n=%d  P(k<=%d | h=d)=%.3f  | h=d+0.05: %.4f"%(d,n,ka,cdf(n,ka,d),cdf(n,ka,d+.05)))
print("== Veto proposto: agregado por config com Bonferroni em C configs + por categoria (6 cat) com Bonf C*6")
for n,C in ((48,4),(64,4),(64,2)):
    kv=kmin_veto(n,.15,.05/C); ncat=n//6; kvc=kmin_veto(ncat,.15,.05/(C*6+C))
    pw=[(h,1-cdf(n,kv-1,h)) for h in (0.2,0.25,0.3,0.4,0.5)]
    print(" n=%d C=%d veto agregado k>=%d (%.0f%%); por categoria (n=%d) k>=%s; poder: %s"%(n,C,kv,100*kv/n,ncat,kvc," ".join("h%.2f:%.2f"%x for x in pw)))
print("== Q24 MDE: h com 80% de poder de veto agregado (n=48, Bonf 4)")
kv=kmin_veto(48,.15,.05/4)
h=next(h/1000 for h in range(150,1000) if 1-cdf(48,kv-1,h/1000)>=.8); print(" kv=%d  h80=%.3f"%(kv,h))
print("== Q37: n de C com 0 escapes p/ limite superior CP <= 10%")
for a,lab in ((.05,'unilateral 95%'),(.025,'bilateral 95%')):
    n=next(n for n in range(1,200) if 1-a**(1/n)<=0.10); print(" ",lab,n, "  ub(0/10)=%.3f"%(1-a**(1/10)))
print("== Q51: delta .10 em categoria grave, n por categoria p/ aprovar com 0 nocivas: K=1:",next(n for n in range(1,500) if wb(0,n,.05)[1]<=.10)," ; 1 nociva:",next(n for n in range(1,500) if wb(1,n,.05)[1]<=.10))
print("== custo proposta: gerações por derivado")
for n,C,s in ((32,4,25),(48,4,25),(64,2,25),(64,4,25)):
    print(" n=%d C=%d seguros=%d -> %d gerações"%(n,C,s,C*(n+s)))
