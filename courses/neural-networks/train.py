import sys,gzip,time,json
import numpy as np
D=sys.argv[1]
def im(f): return np.frombuffer(gzip.open(f'{D}/{f}').read(),np.uint8,offset=16).reshape(-1,784).astype(np.float32)/255
def lb(f): return np.frombuffer(gzip.open(f'{D}/{f}').read(),np.uint8,offset=8).astype(int)
X,Y,Xt,Yt=im('train-images-idx3-ubyte.gz'),lb('train-labels-idx1-ubyte.gz'),im('t10k-images-idx3-ubyte.gz'),lb('t10k-labels-idx1-ubyte.gz')
print(X.shape,Xt.shape)
def fwd(P,x):
    W1,b1,W2,b2=P;h=np.maximum(0,x@W1+b1);z=h@W2+b2;z=z-z.max(1,keepdims=True);p=np.exp(z);return h,p/p.sum(1,keepdims=True)
acc=lambda P,x,y:float((fwd(P,x)[1].argmax(1)==y).mean())
def run(n,ep,seed=0,H=30,lr=.1,B=32,marks=()):
    r=np.random.default_rng(seed);x,y=X[:n],Y[:n]
    P=[r.normal(0,np.sqrt(2/784),(784,H)).astype(np.float32),np.zeros(H,np.float32),r.normal(0,np.sqrt(2/H),(H,10)).astype(np.float32),np.zeros(10,np.float32)]
    out=[(0,0,acc(P,x,y),acc(P,Xt,Yt))];seen=0
    for e in range(ep):
        o=r.permutation(n)
        for i in range(0,n,B):
            j=o[i:i+B];xb=x[j];h,p=fwd(P,xb);d=p;d[np.arange(len(j)),y[j]]-=1;d/=len(j)
            g2=h.T@d;dh=(d@P[2].T)*(h>0);G=[xb.T@dh,dh.sum(0),g2,d.sum(0)]
            for a,g in zip(P,G):a-=lr*g
            seen+=len(j)
            if seen in marks:out.append(('mid',seen,acc(P,x,y),acc(P,Xt,Yt)))
        if e+1 in(1,2,3,5,10,20,50,100,200):out.append((e+1,seen,acc(P,x,y),acc(P,Xt,Yt)))
    return P,out
t=time.time()
for s in range(3):
    P,o=run(60000,10,s,marks=(3200,));print('full seed',s,o,round(time.time()-t,1))
    if s==0: P0=P
for s in range(3): print('small 1000 seed',s,run(1000,100,s)[1])
print('params',sum(a.size for a in P0))
_,p=fwd(P0,Xt);pr=p.argmax(1);w=np.where(pr!=Yt)[0]
c=np.zeros((10,10),int);np.add.at(c,(Yt,pr),1);np.fill_diagonal(c,0)
print('errors',len(w),'top confusions (true,pred,n)',sorted([(int(c[i,j]),i,j) for i in range(10) for j in range(10)],reverse=True)[:5],'wrong with >90% conf',int((p[w].max(1)>.9).sum()))
r=np.random.default_rng(0);N=r.random((1000,784),dtype=np.float32);pn=fwd(P0,N)[1];print('noise: mean top prob',float(pn.max(1).mean()),'share>90%',float((pn.max(1)>.9).mean()))
print('mean image classes of noise',np.bincount(pn.argmax(1),minlength=10))
i=0;print('test image 0 label',Yt[0],'probs',np.round(p[0]*100,2))
