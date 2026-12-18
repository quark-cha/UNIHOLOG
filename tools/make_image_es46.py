from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

GF_EXP=[0]*512; GF_LOG=[0]*256
x=1
for i in range(255):
    GF_EXP[i]=x; GF_LOG[x]=i; x <<= 1
    if x & 0x100: x ^= 0x11d
for i in range(255,512): GF_EXP[i]=GF_EXP[i-255]
def gf_mul(a,b): return 0 if a==0 or b==0 else GF_EXP[GF_LOG[a]+GF_LOG[b]]
def rs_generator(deg):
    poly=[1]
    for i in range(deg):
        new=[0]*(len(poly)+1)
        for j,c in enumerate(poly): new[j]^=gf_mul(c,GF_EXP[i]); new[j+1]^=c
        poly=new
    return poly
def rs_compute(data,deg):
    gen=rs_generator(deg); res=[0]*deg
    for b in data:
        factor=b^res[0]; res=res[1:]+[0]
        for j in range(deg): res[j]^=gf_mul(gen[j],factor)
    return res
class BitBuf:
    def __init__(self): self.bits=[]
    def append(self,val,n):
        for i in range(n-1,-1,-1): self.bits.append((val>>i)&1)
    def bytes(self):
        out=[]
        for i in range(0,len(self.bits),8):
            v=0
            for b in self.bits[i:i+8]: v=(v<<1)|b
            out.append(v)
        return out

def qr_image(data_str,pixels=260):
    data=data_str.encode('utf-8'); version=5; size=37; data_cw=108; ec_cw=26
    bb=BitBuf(); bb.append(0b0100,4); bb.append(len(data),8)
    for b in data: bb.append(b,8)
    cap=data_cw*8; bb.append(0,min(4,cap-len(bb.bits)))
    while len(bb.bits)%8: bb.append(0,1)
    code=bb.bytes(); pads=[0xec,0x11]; p=0
    while len(code)<data_cw: code.append(pads[p%2]); p+=1
    allcw=code+rs_compute(code,ec_cw)
    m=[[None]*size for _ in range(size)]
    def setm(r,c,v):
        if 0<=r<size and 0<=c<size: m[r][c]=v
    def finder(r,c):
        for dr in range(-1,8):
            for dc in range(-1,8):
                rr=r+dr; cc=c+dc
                if 0<=rr<size and 0<=cc<size:
                    setm(rr,cc,0<=dr<=6 and 0<=dc<=6 and (dr in (0,6) or dc in (0,6) or (2<=dr<=4 and 2<=dc<=4)))
    finder(0,0); finder(0,size-7); finder(size-7,0)
    for i in range(8,size-8): setm(6,i,i%2==0); setm(i,6,i%2==0)
    for cr,cc in [(30,30)]:
        for dr in range(-2,3):
            for dc in range(-2,3): setm(cr+dr,cc+dc,max(abs(dr),abs(dc))!=1)
    setm(29,8,True)
    for i in range(9):
        if m[8][i] is None: setm(8,i,False)
        if m[i][8] is None: setm(i,8,False)
    for i in range(8):
        if m[size-1-i][8] is None: setm(size-1-i,8,False)
        if m[8][size-1-i] is None: setm(8,size-1-i,False)
    bits=[]
    for cw in allcw:
        for i in range(7,-1,-1): bits.append((cw>>i)&1)
    idx=0; up=True; c=size-1
    while c>0:
        if c==6: c-=1
        rows=range(size-1,-1,-1) if up else range(size)
        for r in rows:
            for cc in [c,c-1]:
                if m[r][cc] is None:
                    bit=bits[idx] if idx<len(bits) else 0; idx+=1
                    if (r+cc)%2==0: bit^=1
                    setm(r,cc,bool(bit))
        up=not up; c-=2
    data_fmt=(0b01<<3)|0; rem=data_fmt<<10; gen=0x537
    for i in range(14,9,-1):
        if (rem>>i)&1: rem ^= gen<<(i-10)
    fmt=((data_fmt<<10)|rem)^0x5412; f=[(fmt>>i)&1 for i in range(15)]
    coords1=[(8,0),(8,1),(8,2),(8,3),(8,4),(8,5),(8,7),(8,8),(7,8),(5,8),(4,8),(3,8),(2,8),(1,8),(0,8)]
    coords2=[(36,8),(35,8),(34,8),(33,8),(32,8),(31,8),(30,8),(8,29),(8,30),(8,31),(8,32),(8,33),(8,34),(8,35),(8,36)]
    for (r,c),bit in zip(coords1,f): m[r][c]=bool(bit)
    for (r,c),bit in zip(coords2,f): m[r][c]=bool(bit)
    border=4; scale=pixels//(size+2*border); out_size=(size+2*border)*scale
    im=Image.new('RGB',(out_size,out_size),'white'); dr=ImageDraw.Draw(im)
    for r in range(size):
        for c in range(size):
            if m[r][c]: dr.rectangle(((c+border)*scale,(r+border)*scale,(c+border+1)*scale-1,(r+border+1)*scale-1),fill='black')
    return im.resize((pixels,pixels),Image.Resampling.NEAREST)

OUT=Path(r'C:\Users\vedq\Documents\Codex\2026-08-24\referenced-chatgpt-conversation-this-is-an-2\outputs'); OUT.mkdir(parents=True,exist_ok=True)
img=Image.new('RGB',(1400,1000),'#f6f7fb'); d=ImageDraw.Draw(img)
navy='#101827'; blue='#1d4ed8'; cyan='#047c95'; green='#047857'; gray='#4b5563'; light='#d9dee8'; white='#ffffff'; red='#b91c1c'
def f(name,size):
    p=Path(r'C:\Windows\Fonts')/name
    return ImageFont.truetype(str(p),size)
F_title=f('DejaVuSans-Bold.ttf',48); F_sub=f('DejaVuSans.ttf',24); F_h=f('DejaVuSans-Bold.ttf',27); F_body=f('DejaVuSans.ttf',22); F_b=f('DejaVuSans-Bold.ttf',22); F_formula=f('DejaVuSans.ttf',30); F_small=f('DejaVuSans.ttf',17); F_foot=f('DejaVuSans-Bold.ttf',20)

def text(x,y,s,font,fill=navy): d.text((x,y),s,font=font,fill=fill)
# Header
d.rounded_rectangle((40,35,1360,160),radius=18,fill=navy)
text(75,58,'Demostración de la Hipótesis de Riemann',F_title,white)
text(78,123,'ES_46 · cierre de onda, estabilidad y recta crítica',F_sub,'#dbeafe')
# Left
d.rounded_rectangle((50,190,805,910),radius=14,fill=white,outline=light,width=2)
text(85,220,'1 · Cierre de onda',F_h,blue)
text(85,270,'Para una onda confinada:',F_body)
text(112,312,'L = nλ',F_formula)
text(85,370,'n es el número de ciclos contenidos en el cierre.',F_body,gray)
text(85,420,'Se define:',F_body)
text(112,462,'ρ = dist(n, ℕ⁺)',F_formula)
text(85,525,'ρ es la distancia al entero positivo más cercano',F_b)
text(85,560,'del número de ciclos n.',F_b)
d.rounded_rectangle((85,625,765,785),radius=12,fill='#eff6ff',outline='#bfdbfe',width=2)
text(115,648,'Clasificación completa',F_h,blue)
text(115,700,'ρ = 0  ⇔  cierre exacto en fase  ⇔  estado estable',F_b)
text(115,745,'0 < ρ ≤ 1/2  ⇔  cierre no estable',F_b)
text(85,830,'El 1/2 aparece antes de Riemann:',F_body,gray)
text(85,862,'máxima distancia posible al entero más cercano.',F_body,gray)
# Right upper
d.rounded_rectangle((835,190,1350,535),radius=14,fill=white,outline=light,width=2)
text(870,220,'2 · Transporte a U_Rim',F_h,cyan)
text(870,270,'Para un cero no trivial:',F_body)
text(900,310,'z = a ± ib',F_formula)
text(870,370,'Coordenada transversal:',F_body)
text(900,412,'ρ_R = |a − 1/2|',F_formula)
text(870,475,'Correspondencia conservada:',F_body)
text(900,510,'ρ = ρ_R = |a − 1/2|',F_formula)
# Right lower proof
d.rounded_rectangle((835,560,1065,910),radius=14,fill='#f0fdf4',outline='#bbf7d0',width=2)
text(865,590,'3 · Absurdo',F_h,green)
text(865,640,'Si a ≠ 1/2:',F_body)
text(890,680,'|a − 1/2| > 0',F_formula)
text(865,735,'por tanto ρ > 0.',F_body)
text(865,785,'ρ > 0 es no estable.',F_b,red)
text(865,840,'Conclusión:',F_body)
text(890,875,'Re(z) = 1/2',F_formula,green)
# QR panel
d.rounded_rectangle((1090,560,1350,910),radius=14,fill=white,outline=light,width=2)
pdf='https://estradad.es/ver_trabajo.php?trabajo=/teorias/pdf/UNIHOLOG/ES_46_Revision4_completa_y_rigurosa.pdf'
qr=qr_image(pdf,220); img.paste(qr,(1110,585))
text(1120,820,'QR: PDF directo',F_b)
text(1120,855,'Zenodo: 17172925',F_small,gray)
text(1120,880,'DOI: 10.5281/zenodo.17172925',F_small,gray)
# Footer
d.rounded_rectangle((50,930,1350,975),radius=10,fill=navy)
text(78,943,'La recta crítica no se asume. Se obtiene. · AC/ADEC + Lean 4',F_foot,white)
out=OUT/'ES46_Riemann_LinkedIn_1400x1000_v2.png'
img.save(out,quality=95)
print(out)
