# TAE FIND 아이콘: TAESTEP 의 남색 둥근 사각 + 계단 상자 3개를 돋보기 안에, 손잡이는 주황
from PIL import Image, ImageDraw, ImageFilter
import sys
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def mark(S, shape='squircle'):
    im=Image.new('RGBA',(S,S),(0,0,0,0))
    # 바탕 그라데이션
    grad=Image.new('RGBA',(S,S))
    gp=grad.load()
    c1=(0x1A,0x36,0x68); c2=(0x05,0x0C,0x1F)
    for y in range(S):
        for x in range(S):
            t=min(1,max(0,(x*0.45+y*0.75)/(S*1.2)))
            gp[x,y]=lerp(c1,c2,t)+(255,)
    mask=Image.new('L',(S,S),0); md=ImageDraw.Draw(mask)
    if shape=='squircle': md.rounded_rectangle([0,0,S-1,S-1],radius=int(S*0.23),fill=255)
    else: md.ellipse([0,0,S-1,S-1],fill=255)
    im.paste(grad,(0,0),mask)
    d=ImageDraw.Draw(im)
    # 위쪽 은은한 빛
    hl=Image.new('RGBA',(S,S),(0,0,0,0)); hd=ImageDraw.Draw(hl)
    hd.ellipse([-S*0.3,-S*0.8,S*1.3,S*0.40],fill=(95,212,255,34)); hl=hl.filter(ImageFilter.GaussianBlur(S*0.06))
    im=Image.alpha_composite(im,Image.composite(hl,Image.new('RGBA',(S,S),(0,0,0,0)),mask))
    d=ImageDraw.Draw(im)
    u=lambda v:v*S
    # 손잡이 (주황)
    w=u(0.095)
    d.line([u(0.60),u(0.60),u(0.765),u(0.765)],fill=(0xFF,0x8A,0x3D,255),width=int(w))
    for (x,y) in [(0.765,0.765)]:
        d.ellipse([u(x)-w/2,u(y)-w/2,u(x)+w/2,u(y)+w/2],fill=(0xFF,0x8A,0x3D,255))
    # 렌즈 (흰 고리)
    cx=cy=u(0.44); r=u(0.225); sw=int(u(0.068))
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(255,255,255,255),width=sw)
    # 계단 상자 3개 (TAESTEP)
    rr=int(u(0.018))
    for (x,y,col) in [(0.292,0.468,(255,255,255,255)),(0.392,0.400,(255,255,255,255)),(0.492,0.332,(0x5F,0xD4,0xFF,255))]:
        d.rounded_rectangle([u(x),u(y),u(x+0.090),u(y+0.066)],radius=rr,fill=col)
    return im
big=mark(1024).resize((256,256),Image.LANCZOS)
big.save('src/app.ico',sizes=[(16,16),(20,20),(24,24),(32,32),(40,40),(48,48),(64,64),(128,128),(256,256)])
if len(sys.argv)>1:
    big.save(sys.argv[1]+'/icon256.png')
    for s in (16,32,48): mark(1024).resize((s,s),Image.LANCZOS).resize((s*6,s*6),Image.NEAREST).save(f'{sys.argv[1]}/icon{s}.png')
