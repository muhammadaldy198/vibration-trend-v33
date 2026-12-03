#v33
import os,json as j
m=lambda a:sorted(a)[~len(a)//2]
I,O=[os.getenv('MAKEFUN_'+s+'_DIR','/'+s.lower())for s in('INPUT','OUTPUT')]
L='sustained_rise step_stable spike_recovery no_change insufficient_data'.split()
f=os.listdir(I)[0];T,V=zip(*[p for p in zip(*j.load(open(I+'/'+f)).values())if p[1]>.15]);n=len(V);l,o=4,None
if min(n,T[-1]-T[0])>14:
 b=m(V[:15]);s=[m(V[i:i+6])/b for i in range(n)];t=s[-6];u=.5+.5*max(s)
 if u<1.085:l=3
 else:o=next(T[i]for i in range(15,n)if s[i]>min(1.3,u));l=2 if t<u else t<1.2*s[n-n//7-6]
j.dump({'label':L[l],'onset_time':o},open(O+'/'+f[:-2]+'out','w'))