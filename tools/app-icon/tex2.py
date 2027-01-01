exec(open('tex.py').read().split('# 문 안쪽 소용돌이')[0])
# 아이콘 네모 전체가 문: 가장자리 = 푸른 기운, 안 = 불의 소용돌이
def sq(f,cx=.10,cy=-.12,edge=.80,calm=0,pw=4.6):
    P=(np.abs(x)**pw+np.abs(y)**pw)**(1/pw)
    X=x-cx;Y=y-cy;Q=np.hypot(X,Y);m=np.clip((P-.25)/.6,0,1);m=m*m*(3-2*m);Rn=Q*(1-m)+P*1.0*m;a=np.arctan2(Y,X)/(2*np.pi);L=np.log(Rn+.07)
    n1,n2=tile(1.8),tile(1.8);w=samp(n2,a+.3,L*.35)*.035;t=a+.5*L;s=samp(n1,t+w,L*.42+w);arm=.5+.5*np.cos(2*np.pi*4*(t+w*2))
    v=(.20+.46*arm**1.5*(1-.3*Rn)+.20*s)*np.clip(1.2-Rn*.75,0,1)+1.0*np.exp(-(Rn/.19)**2)+.38*np.exp(-(Rn/.42)**2);v*=1-.5*np.clip((Rn-.6)/.25,0,1)
    v=v*(1-calm*np.clip((Rn-.12)/.5,0,1)*.62)
    fire=ramp(v,[(.012,.005,.03),(.14,.012,.03),(.58,.06,.015),(1,.31,.03),(1,.70,.22),(1,.98,.88)])
    d=P-edge;n=tile(1.5,ay=.35);b=a+.2*np.log(Rn+.05);q=samp(n,b*2,Rn*.35);q2=samp(n,b*6,Rn*.6)
    o=np.exp(-np.abs(d)/(.03+.10*np.clip(.8+.85*q+.35*q2,.05,3)));o=np.where(d<0,o*np.exp(d*11),o)
    core=np.exp(-(d/.022)**2);hot=.5+.5*np.cos(2*np.pi*(a-.36));bl=ramp((o*.95+.05)*(1-calm*.35),[(.002,.02,.10),(.01,.26,.80),(.12,.78,1),(.9,1,1)])
    k=np.clip((d+.012)/.03,0,1)[...,None];c=fire*(1-k)+bl*k;g=(o*np.where(d<0,1,0))[...,None];c=c+bl*g*.8
    c=c*(1-core[...,None])+(np.array([.22,.86,1])*(1-hot[...,None]*.8)+np.array([1,1,1])*hot[...,None]*.8)*core[...,None];save(c,np.ones_like(R),f)
sq('sq-c.png',.17,-.24,.90,.92)
sq('sq-r.png',.14,-.19,.77,.92,2.0)
