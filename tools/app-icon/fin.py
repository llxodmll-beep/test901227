import sys
from PIL import Image, ImageFilter, ImageChops, ImageDraw
import numpy as np
for n in sys.argv[1:]:
    a=Image.open(f'r-{n}.png').convert('RGB');w=a.width;x=np.asarray(a,float)/255;m=x.max(2);sat=(m-x.min(2));b=x*np.clip((m-.6)*3,0,1)[...,None]*np.clip(sat*2.5,.05,1)[...,None]
    g=Image.fromarray((b*255).astype('uint8'));o=a
    for r,k in((.02,.3),(.08,.9)):o=ImageChops.screen(o,g.filter(ImageFilter.GaussianBlur(w*r)).point(lambda v,k=k:int(v*k)))
    q=Image.new('L',(w*2,w*2),0);ImageDraw.Draw(q).rounded_rectangle((0,0,w*2-1,w*2-1),w*2*.227,fill=255);o=o.convert('RGBA');o.putalpha(q.resize((w,w),3))
    e=Image.new('RGBA',(w*2,w*2),0);ImageDraw.Draw(e).rounded_rectangle((3,3,w*2-4,w*2-4),w*2*.224,outline=(157,184,255,80),width=max(2,w//90));o.alpha_composite(e.resize((w,w),3));o.save(f'i-{n}.png')
