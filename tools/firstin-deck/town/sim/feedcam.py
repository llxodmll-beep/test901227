import numpy as np, math
ease=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
def cam(t):
    u = max(0, min(1, (t - 1.8) / 7.8)); v = u / .36 * .25 if u < .36 else (.25 + (u - .36) / .30 * .5 if u < .66 else .75 + (u - .66) / .34 * .25); v = .5 * v + .5 * (u - math.sin(2 * math.pi * u) / (2 * math.pi) * .3); k0 = ease(t / 1.8); k2 = ease((t - 9.4) / 1.8); a_ = math.radians(-90 - 360 * v); r_ = 31 + 1.5 * math.sin(2 * math.pi * v * 4 - 1.57)
    V=lambda *a:np.array(a,float);L=lambda a,b,k:a+(b-a)*k
    pt=V(r_*math.cos(a_),r_*math.sin(a_),21);p0=V(-9.4,-18.4,8.);pr=V(-11.5,-11.,25.5);kz=ease(t/1.25);p=L(p0,pt,k0);p[2]=8+13*kz;p=L(p,pr,k2)
    return p,L(L(V(-3.5,-6,2.2),V(0,-2.,4.2),k0),V(-.9,-.2,12.4),k2),27+4*k2+27*(1-k0)
def proj(f,X,W=640,H=430,FP=15):
    p,q,l=cam(f/FP);d=q-p;d/=np.linalg.norm(d);s=np.cross(d,[0,0,1]);s/=np.linalg.norm(s);u=np.cross(s,d);X=np.atleast_2d(X)-p;z=X@d;F=l/36*W
    return np.stack([W/2+F*(X@s)/z,H/2-F*(X@u)/z],1),z
