from pro import *
def only(dark=True,k=1.12):
    d=brush(arc(204,82,R+13),lambda t:.8+6.8*math.sin(math.pi*t));g=sign(k)
    if not dark: g=g.replace('fill="#fff"/>','fill="#14213D"/>').replace('height="450" fill="#14213D"/>','height="450" fill="#fff"/>')
    return f'<svg width="930" height="330" viewBox="2 62 930 330"><path d="{d}" fill="{O if dark else "#D9601A"}"/><image x="{CX-R}" y="{CY-R}" width="{2*R}" height="{2*R}" href="data:image/png;base64,{PG}"/><g transform="translate(6 12)">{g if dark else g.replace(O,"#D9601A")}</g></svg>'
for n,dk in (('d',1),('l',0)): open('m_%s.html'%n,'w').write('<body style="margin:0">'+only(dk))
open('t.html','w').write('<body style="margin:0">'+lock('',sign(1.12)))
