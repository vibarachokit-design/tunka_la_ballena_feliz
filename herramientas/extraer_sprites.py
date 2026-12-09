from PIL import Image
import numpy as np
from scipy import ndimage
def bodies(path,n,dil=6,near=140):
    im=Image.open(path).convert('RGBA');A=np.array(im);a=A[:,:,3]>16
    lab,k=ndimage.label(ndimage.binary_dilation(a,iterations=dil))
    sl=ndimage.find_objects(lab);areas=ndimage.sum(a,lab,range(1,k+1))
    order=np.argsort(-areas);main=list(order[:n]);rest=list(order[n:])
    groups={m:[m] for m in main}
    def box(i):s=sl[i];return s[1].start,s[0].start,s[1].stop,s[0].stop
    for r in rest:
        if areas[r]<15:continue
        x0,y0,x1,y1=box(r);cxr=(x0+x1)/2;cyr=(y0+y1)/2;best=None
        for m in main:
            X0,Y0,X1,Y1=box(m);dx=max(X0-cxr,0,cxr-X1);dy=max(Y0-cyr,0,cyr-Y1);d=(dx*dx+dy*dy)**.5
            if best is None or d<best[0]:best=(d,m)
        if best[0]<near:groups[best[1]].append(r)
    out=[]
    for m in main:
        bx=box(m);ids=[g+1 for g in groups[m]];mask=np.isin(lab,ids)&a
        ys,xs=np.where(mask);X0,Y0,X1,Y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
        C=A.copy();C[~mask]=0;crop=Image.fromarray(C).crop((X0,Y0,X1,Y1))
        # body center (main comp only)
        bcx=(bx[0]+bx[2])/2-X0;bcy=(bx[1]+bx[3])/2-Y0
        out.append(dict(img=crop,cx=bcx,cy=bcy,ox=(bx[0]+bx[2])/2,oy=(bx[1]+bx[3])/2))
    # reading order: rows by y
    out.sort(key=lambda o:(o['oy'],o['ox']))
    rows=[];
    for o in out:
        if rows and abs(rows[-1][0]['oy']-o['oy'])<120:rows[-1].append(o)
        else:rows.append([o])
    res=[];[res.extend(sorted(r,key=lambda o:o['ox'])) for r in rows]
    return res
def pack(frames,cols,out,pad=10):
    # cell large enough to center each body
    hw=max(max(f['cx'],f['img'].width-f['cx']) for f in frames);hh=max(max(f['cy'],f['img'].height-f['cy']) for f in frames)
    cw=int(2*hw+pad*2);ch=int(2*hh+pad*2);rows=(len(frames)+cols-1)//cols
    at=Image.new('RGBA',(cw*cols,ch*rows),(0,0,0,0))
    for i,f in enumerate(frames):
        x=(i%cols)*cw+int(cw/2-f['cx']);y=(i//cols)*ch+int(ch/2-f['cy']);at.alpha_composite(f['img'],(x,y))
    at.save(out);return cw,ch
def clean(path,near=50):
    im=Image.open(path).convert('RGBA');A=np.array(im);a=A[:,:,3]>16
    lab,k=ndimage.label(ndimage.binary_dilation(a,iterations=4));areas=ndimage.sum(a,lab,range(1,k+1));sl=ndimage.find_objects(lab)
    m=int(np.argmax(areas));s=sl[m];keep=[m+1]
    for i in range(k):
        if i==m:continue
        t=sl[i];dx=max(s[1].start-t[1].stop,0,t[1].start-s[1].stop);dy=max(s[0].start-t[0].stop,0,t[0].start-s[0].stop)
        touches=t[0].start<=13 or t[1].start<=13 or t[0].stop>=A.shape[0]-13 or t[1].stop>=A.shape[1]-13
        if (dx*dx+dy*dy)**.5<near and not (touches and areas[i]<areas[m]*.15):keep.append(i+1)
    mask=np.isin(lab,keep)&a;A[~mask]=0;o=Image.fromarray(A);return o.crop(o.getbbox())
