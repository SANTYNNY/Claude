import sys
p=sys.argv[1];s=open(p).read()
def tr(a,b,n=None):
    global s
    c=s.count(a); assert c>0,(a[:60]); s=s.replace(a,b)
# corpo: a parte iluminada é o próprio feijão deslocado para a luz; o que sobra vira a sombra toon (borda dura, segue a silhueta)
tr("g.save();beanPath(g,B.cx,by,B.w,B.h);g.clip();g.fillStyle=c.cor;g.beginPath();g.ellipse(B.cx-B.w*.16,by+B.h*.38,B.w*.58,B.h*.64,0,0,7);g.fill();g.restore();",
   "g.save();beanPath(g,B.cx,by,B.w,B.h);g.clip();g.fillStyle='rgba(28,18,72,.42)';g.fillRect(B.cx-B.w,by-10,B.w*2,B.h+20);g.fillStyle=c.cor;beanPath(g,B.cx-B.w*.34,by-B.h*.06,B.w,B.h*1.0);g.fill();g.restore();")
# cabeça: sombra toon em meia-lua do lado oposto à luz
tr("g.fillStyle=c.cabS||TOK.sombra;headPath(g,hx,hy,hr);g.fill();","g.fillStyle=c.cabS||TOK.sombra;headPath(g,hx,hy,hr);g.fill();g.fillStyle='rgba(28,18,72,.30)';headPath(g,hx,hy,hr);g.fill();")
tr("g.ellipse(hx-hr*.08,hy-hr*.14,hr*1.0,hr*.94,0,0,7)","g.ellipse(hx-hr*.34,hy-hr*.22,hr*1.02,hr*1.0,0,0,7)")
# cão: corpo com a mesma lógica
tr("g.save();dogBody(g,cx,cy,rx,ry);g.clip();g.fillStyle=cor;g.beginPath();g.ellipse(cx-10,cy-36,rx*1.1,ry*.95,0,0,7);g.fill();",
   "g.save();dogBody(g,cx,cy,rx,ry);g.clip();g.fillStyle='rgba(28,18,72,.42)';g.fillRect(cx-rx*1.5,cy-ry*1.6,rx*3,ry*3.2);g.fillStyle=cor;g.beginPath();g.ellipse(cx-22,cy-ry*.5,rx*1.08,ry*.82,0,0,7);g.fill();")
open(p.replace('index.html','index_toon.html'),'w').write(s)
print('ok')
