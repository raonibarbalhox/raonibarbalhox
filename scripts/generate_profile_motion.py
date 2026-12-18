"""Original procedural motion graphics. Python 3.11+ / Pillow / numpy."""
from pathlib import Path
from math import sin, cos, pi, tau
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import os
OUT=Path(__file__).resolve().parents[1]/'assets'/'profile-v2'
OUT.mkdir(parents=True, exist_ok=True)
FONT=Path(os.environ.get('PROFILE_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
MONO=os.environ.get('PROFILE_MONO_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')
INK=(237,244,255); MUTED=(151,170,198); CYAN=(69,223,255); VIOLET=(168,154,255); MINT=(85,234,177); DARK=(9,14,26)
def font(size,bold=False,mono=False):
    path=MONO if mono else str(FONT/('Inter_700Bold.ttf' if bold else 'Inter_400Regular.ttf'))
    try:return ImageFont.truetype(path,size)
    except OSError:
        return ImageFont.truetype('DejaVuSansMono.ttf' if mono else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'),size)
def t(d,xy,s,size,fill=INK,bold=False,mono=False,anchor=None):
    d.text(xy,s,font=font(size,bold,mono),fill=fill,anchor=anchor)
def bg(w,h):
    yy,xx=np.mgrid[0:h,0:w]; result=np.zeros((h,w,3),np.float64)+np.array(DARK)
    for x,y,c,r in [(w*.84,h*.25,(24,15,65),w*.34),(w*.12,h*.9,(3,37,55),w*.32)]:
        f=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))
        result+=f[:,:,None]*np.array(c)
    im=Image.fromarray(np.uint8(np.clip(result,0,255)),'RGB');d=ImageDraw.Draw(im)
    for x in range(20,w,29):
        for y in range(20,h,29):d.point((x,y),fill=(36,46,65))
    d.rounded_rectangle((1,1,w-2,h-2),radius=22,outline=(49,62,88),width=2)
    return im
def glow(im, x,y,c,r=5):
    dr=ImageDraw.Draw(im)
    for rr,f in [(r*3,.12),(r*2,.25),(r,.95)]:
        dr.ellipse((x-rr,y-rr,x+rr,y+rr),fill=tuple(int(v*f+14) for v in c))
def pill(d,xy,s,c):
    x,y=xy;f=font(15,True,True);w=int(d.textlength(s,font=f))+28
    d.rounded_rectangle((x,y,x+w,y+32),16,fill=(23,35,53),outline=(50,66,92))
    d.text((x+14,y+7),s,font=f,fill=c)
def header():
    w,h=1000,306;base=bg(w,h);d=ImageDraw.Draw(base)
    # restrained editorial typography, clear at README width
    d.line((36,35,92,35),fill=CYAN,width=3)
    t(d,(36,48),'RAONI / ENGINEERING LAB',16,CYAN,True,True)
    t(d,(34,83),'AI that ships.',61,INK,True)
    t(d,(37,163),'Systems you can trust.',27,(190,206,233),True)
    t(d,(37,207),'AI AGENTS  /  SOFTWARE  /  AUTOMATION',15,MUTED,False,True)
    pill(d,(36,253),'BRAZIL  ·  BUILDING GLOBALLY',CYAN)
    cx,cy=816,151
    # glass core with overlapping concentric rings
    for n, (rx,ry,col) in enumerate([(143,100,(51,75,118)),(118,83,(67,92,151)),(92,65,(72,109,166)),(65,47,(92,97,145))]):
        d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline=col,width=2)
        for a in range(0,360,30):
            a=a*pi/180; x=cx+rx*cos(a);y=cy+ry*sin(a)
            d.ellipse((x-2,y-2,x+2,y+2),fill=(90,110,148))
    # hexagonal stacked core
    def hexagon(r,dy=0):return [(cx+r*cos(pi/6+k*tau/6),cy+dy+r*sin(pi/6+k*tau/6)) for k in range(6)]
    for dy,col in [(12,(15,35,69)),(5,(44,69,119)),(-3,(28,45,87))]:d.polygon(hexagon(49,dy),fill=col,outline=(93,135,190),width=2)
    d.polygon(hexagon(30,-5),fill=(35,74,108),outline=CYAN,width=2);t(d,(cx,cy-6),'AI',23,INK,True,anchor='mm')
    for a,c in [(pi/6,CYAN),(pi*0.95,VIOLET),(pi*1.65,MINT)]:
        x=cx+143*cos(a);y=cy+100*sin(a);d.line((cx+49*cos(a),cy+40*sin(a),x,y),fill=(49,73,111),width=1)
        d.rounded_rectangle((x-16,y-16,x+16,y+16),5,fill=(17,30,51),outline=c,width=2)
        d.ellipse((x-4,y-4,x+4,y+4),fill=c)
    frames=[]
    for i in range(32):
        im=base.copy();dr=ImageDraw.Draw(im);a=tau*i/32
        for j,(rx,ry,c) in enumerate([(143,100,CYAN),(118,83,VIOLET),(92,65,MINT)]):
            q=a+j*tau/3;dr.arc((cx-rx,cy-ry,cx+rx,cy+ry),start=(q*180/pi)%360,end=(q*180/pi)%360+38,fill=c,width=3)
            glow(im,cx+rx*cos(q),cy+ry*sin(q),c,4)
        # tiny moving edge sweep rather than distracting flash
        x=680+int(280*(.5+.5*sin(a)));dr.line((max(680,x-27),290,min(962,x+27),290),fill=CYAN,width=2)
        frames.append(im)
    return frames

def ecosystem():
    w,h=1000,365;base=bg(w,h);d=ImageDraw.Draw(base)
    t(d,(30,24),'THE BUILD PORTFOLIO',17,CYAN,True,True)
    t(d,(30,52),'Four tracks. One engineering mindset.',30,INK,True)
    items=[(30,104,'HyperBoosters','AI for business',CYAN,'HB'),(510,104,'HyperAgents','MCP agent toolkit',VIOLET,'16'),(30,232,'AnotaMeu','Food-service SaaS',MINT,'AM'),(510,232,'Content Factory','AI media pipeline',CYAN,'CF')]
    for x,y,title,desc,c,ic in items:
        d.rounded_rectangle((x,y,x+460,y+108),16,fill=(16,27,46),outline=(55,70,96),width=2)
        d.rounded_rectangle((x+18,y+23,x+81,y+86),12,fill=(26,40,64),outline=c,width=2)
        t(d,(x+50,y+55),ic,22,c,True,True,anchor='mm')
        t(d,(x+99,y+21),title,25,INK,True);t(d,(x+99,y+58),desc,18,MUTED)
        d.line((x+393,y+72,x+436,y+72),fill=(59,75,104),width=2)
        for k in range(3):d.ellipse((x+391+k*16,y+68,x+399+k*16,y+76),fill=(48,61,84))
    frames=[]
    for i in range(24):
        im=base.copy();dr=ImageDraw.Draw(im)
        for j,(x,y,_,__,c,___) in enumerate(items):
            k=(i//3+j)%3;glow(im,x+395+k*16,y+72,c,3)
            q=(i/24+j*.25)%1;px=x+18+q*418
            dr.line((px,y+1,min(x+442,px+45),y+1),fill=c,width=2)
        frames.append(im)
    return frames

def pipeline():
    w,h=1000,208;base=bg(w,h);d=ImageDraw.Draw(base);t(d,(28,23),'ENGINEERING LOOP',16,CYAN,True,True)
    items=[('01','Define','Contract',CYAN),('02','Execute','Tools',VIOLET),('03','Verify','Evidence',MINT),('04','Recover','Retry',CYAN)]
    for i,(n,title,desc,c) in enumerate(items):
        x=28+i*242;d.rounded_rectangle((x,64,x+218,178),13,fill=(18,30,49),outline=(49,66,92),width=2)
        t(d,(x+16,77),n,14,c,True,True);t(d,(x+16,101),title,25,INK,True);t(d,(x+16,139),desc,16,MUTED)
        if i<3:
            d.line((x+218,120,x+240,120),fill=(62,84,117),width=2)
            d.line((x+235,115,x+240,120,x+235,125),fill=(62,84,117),width=2)
    frames=[]
    for i in range(32):
        im=base.copy();dr=ImageDraw.Draw(im);stage=i//8; progress=(i%8)/8;x=28+stage*242;c=items[stage][3]
        dr.rounded_rectangle((x,64,x+218,178),13,outline=c,width=3);dr.line((x+15,165,x+15+int(188*progress),165),fill=c,width=3)
        if stage<3:glow(im,x+218+22*progress,120,c,3)
        frames.append(im)
    return frames

def save(name,frames,duration=125):
    # fixed shared palette preserves stable color fields across frames
    palette=frames[0].quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    indexed=[p.quantize(palette=palette,dither=Image.Dither.NONE) for p in frames]
    indexed[0].save(OUT/(name+'.gif'),save_all=True,append_images=indexed[1:],duration=duration,loop=0,optimize=True,disposal=1)
    frames[0].save(OUT/(name+'.webp'),quality=92,method=6)
    g=Image.open(OUT/(name+'.gif'))
    assert g.is_animated and g.n_frames>10 and g.info.get('loop')==0
    print(name, g.size, g.n_frames, (OUT/(name+'.gif')).stat().st_size)
for name,func in [('hero',header),('ecosystem',ecosystem),('engineering-loop',pipeline)]:
    save(name,func())

# Mobile-specific alternate layouts, not a shrunken desktop graphic.
def mobile(name,items,heading,sub):
    W=540; H=382 if name=='engineering-loop' else 514
    im=bg(W,H);d=ImageDraw.Draw(im)
    t(d,(22,19),heading,18,CYAN,True,True);t(d,(22,48),sub,23,INK,True)
    for i,(title,desc,c,ic) in enumerate(items):
        if name=='engineering-loop':
            x=22+(i%2)*252;y=92+(i//2)*136;w=244;h=122
            d.rounded_rectangle((x,y,x+w,y+h),13,fill=(17,28,47),outline=(49,66,92),width=2)
            t(d,(x+17,y+15),ic,16,c,True,True);t(d,(x+17,y+43),title,27,INK,True);t(d,(x+17,y+80),desc,19,MUTED)
        else:
            x=22;y=88+i*102;w=496;h=91
            d.rounded_rectangle((x,y,x+w,y+h),13,fill=(17,28,47),outline=(49,66,92),width=2)
            d.rounded_rectangle((x+15,y+15,x+75,y+75),10,fill=(25,42,65),outline=c,width=2)
            t(d,(x+45,y+45),ic,21,c,True,True,anchor='mm')
            t(d,(x+93,y+14),title,26,INK,True);t(d,(x+93,y+49),desc,19,MUTED)
    im.save(OUT/(name+'-mobile.webp'),quality=92,method=6)
mobile('ecosystem',[('HyperBoosters','AI for business',CYAN,'HB'),('HyperAgents','MCP agent toolkit',VIOLET,'16'),('AnotaMeu','Food-service SaaS',MINT,'AM'),('Content Factory','AI media pipeline',CYAN,'CF')],'BUILD PORTFOLIO','Projects in active development')
mobile('engineering-loop',[('Define','Contract',CYAN,'01'),('Execute','Tools',VIOLET,'02'),('Verify','Evidence',MINT,'03'),('Recover','Retry',CYAN,'04')],'ENGINEERING LOOP','From request to verified output')
