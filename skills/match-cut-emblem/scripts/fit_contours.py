"""Measure ordered 2D contour correspondence using only a proper similarity transform.
Usage: python fit_contours.py pairs.json [-o report.json] [--samples 128]
Each input is {"name": "...", "source": [[x,y],...], "target": [...], "closed": false}.
Coordinates must be isotropic (e.g. square pixels). No mirror, shear or axis scaling.
"""
import argparse
import json
import math
from pathlib import Path
import numpy as np


def arc_table(points, closed):
    v=np.asarray(points,float)
    if v.ndim!=2 or v.shape[1]!=2 or len(v)<2 or not np.isfinite(v).all():
        raise ValueError('Use at least two finite xy points')
    if closed:v=np.vstack((v,v[0]))
    d=np.r_[0,np.linalg.norm(np.diff(v,axis=0),axis=1).cumsum()]
    keep=np.r_[True,np.diff(d)>1e-10]
    if not d[-1]>1e-9:raise ValueError('Zero-length contour')
    return d[keep]/d[-1],v[keep]


def resample(points,count=128,closed=False):
    d,v=arc_table(points,closed)
    u=np.linspace(0,1,count,endpoint=not closed)
    return np.stack([np.interp(u,d,axis) for axis in v.T],axis=1)


def fit(source,target,closed=False,n=128):
    if n<8:raise ValueError('Use at least 8 samples')
    source_d,source_xy=arc_table(source,closed)
    b=resample(target,n,closed)
    size=float(np.linalg.norm(np.ptp(b,axis=0)))
    def complexify(z):return z[:,0]+1j*z[:,1]
    path,w=complexify(source_xy),complexify(b)
    z=np.interp(np.linspace(0,1,n,endpoint=not closed),source_d,path)
    indices=np.arange(n,dtype=float)
    target_mean=w.mean()
    target_centered=w-target_mean

    def evaluate(v,rev,shift):
        center=v.mean()
        centered=v-center
        norm=np.vdot(centered,centered).real
        if norm==0 or size==0:
            raise ValueError('Degenerate samples; increase --samples or check the contour')
        m=np.vdot(centered,target_centered)/norm
        c=target_mean-m*center
        delta=np.abs(m*v+c-w)/size
        return (float(np.sqrt(np.mean(delta**2))),abs(float(np.angle(m))),
                rev,shift,m,c,delta)

    def refine(candidate):
        # Evaluate the original polyline, not a second interpolation between
        # resampled points. That preserves corners even at fractional shifts.
        rev=candidate[2]
        step=1.
        for _ in range(15):
            if candidate[0]<1e-14:break
            anchor=candidate[3]
            step/=4
            for k in (-4,-3,-2,-1,1,2,3,4):
                shift=(anchor+k*step)%n
                positions=shift-1-indices if rev else indices-shift
                v=np.interp((positions%n)/n,source_d,path)
                trial=evaluate(v,rev,shift)
                if trial[0]<candidate[0]:candidate=trial
        return candidate

    candidates=[]
    for rev,x in [(False,z),(True,z[::-1])]:
        if not closed:
            candidates.append(evaluate(x,rev,0))
            continue
        # Keep competing local minima for near-symmetric outlines. Store only
        # scalar scores during the integer sweep so memory stays linear in n.
        scores=[evaluate(np.roll(x,j),rev,j)[:2] for j in range(n)]
        minima=[j for j in range(n) if scores[j][0]<=scores[j-1][0]
                and scores[j][0]<=scores[(j+1)%n][0]]
        for j in sorted(minima,key=lambda j:(round(scores[j][0],9),scores[j][1]))[:4]:
            candidates.append(refine(evaluate(np.roll(x,j),rev,j)))
    _,_,rev,phase,m,c,delta=min(candidates,key=lambda a:(round(a[0],9),a[1]))
    # Positive shifts follow np.roll, after optional reversal. In the reversed
    # array, element zero is the original sample n-1, not the original origin.
    start=(((phase-1 if rev else -phase)%n)/n) if closed else float(rev)
    return dict(rms_fraction=float(np.sqrt(np.mean(delta**2))),
                p95_fraction=float(np.percentile(delta,95)),max_fraction=float(delta.max()),
                rotation_degrees=float(np.angle(m)*180/math.pi),scale=float(abs(m)),
                reverse_path=rev,roll_samples=round(phase)%n,sample_count=n,
                roll_refined_samples=float(phase),source_start_fraction=float(start),
                matrix=[[float(m.real),-float(m.imag),float(c.real)],
                        [float(m.imag),float(m.real),float(c.imag)],[0.,0.,1.]])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file',type=Path)
    p.add_argument('-o','--out',type=Path)
    p.add_argument('--samples',type=int,default=128)
    args=p.parse_args()
    pairs=json.loads(args.file.read_text(encoding='utf-8'))
    if isinstance(pairs,dict):pairs=[pairs]
    results=[dict(name=k.get('name',str(i)),**fit(k['source'],k['target'],k.get('closed',False),args.samples))
             for i,k in enumerate(pairs)]
    s=json.dumps(results,ensure_ascii=False,indent=2,allow_nan=False)
    if args.out:args.out.write_text(s+'\n',encoding='utf-8')
    else:print(s)


if __name__=='__main__':main()
