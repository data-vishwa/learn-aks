import math
def sim(arr,target=120,mx=24,mn=1,base=1,maxn=4,prov=180,perpod=.5,down_after=600,T=16*3600,start=20,fixed=None,ramp=True):
    q=0.;pods=[(-99)]*mn;nodes=[-99]*base;want=mn;pend=0;hist=[];done=0;log=[];maxq=0;seen=0;nh=0;empty=0;reach=None;mxwait=0
    up=[];  # pod ready times
    rec=[(0,mn)]
    for t in range(T):
        q+=arr(t)
        if t%30==0: seen=q
        if fixed is None and t%15==0:
            d=max(mn,min(mx,math.ceil(seen/target)))
            rec.append((t,d)); rec=[r for r in rec if t-r[0]<=300]
            if d>want: want=min(d,max(want*2,want+4))
            elif max(r[1] for r in rec)<want: want=max(r[1] for r in rec)
        if fixed: want=fixed
        ready_nodes=sum(1 for n in nodes if n<=t); cap=ready_nodes*7
        need=min(maxn,math.ceil(want/7))
        if t%10==0 and need>len(nodes): nodes+= [t+prov]*(need-len(nodes))
        if len(nodes)>max(base,need): empty+=1
        else: empty=0
        if empty>down_after: nodes=nodes[:max(base,need)]; empty=0
        run=min(want,cap)
        while len(up)<run: up.append(t+start)
        while len(up)>run: up.pop()
        r=sum(1 for u in up if u<=t)
        x=min(q,r*perpod); q-=x; done+=x; nh+=len(nodes)/3600
        maxq=max(maxq,q); mxwait=max(mxwait,q/max(.01,min(12,r*perpod)))
        log.append((t,q,want,r,len(nodes),ready_nodes))
    return log,maxq,done,nh
hm=lambda t,s=8: f"{s+t//3600:02d}:{t%3600//60:02d}:{t%60:02d}"
day=lambda t: 0 if t>=36000 else (250/60 if 3*3600<=t<5*3600 else 20000/(8*3600))
log,mq,dn,nh=sim(day)
print('maxq',mq,'done',dn,'node h',nh); last=None
for l in log:
    k=(l[2],l[3],l[4],l[5])
    if k!=last and 3*3600-400<l[0]<3*3600+1200: print(hm(l[0]),round(l[1]),*l[2:])
    last=k
for t in (10000,3*3600+1800,4*3600,5*3600-1,5*3600+600,5*3600+1200,36000,37000): print(hm(t),[round(x) for x in log[t]])
print('batch at 11:00 all 50k')
b=lambda t: 50000 if t==3*3600 else 0
log,mq,dn,nh=sim(b); last=None
for l in log:
    k=(l[2],l[3],l[4],l[5])
    if k!=last and l[0]>3*3600-5: print(hm(l[0]),round(l[1]),*l[2:])
    last=k
print(nh, next(hm(l[0]) for l in log if l[0]>3*3600 and l[1]<.5))
log,mq,dn,nh=sim(b,mx=100,maxn=15); print('nolimit n/a')
