import sys,re
S=sys.argv[1]
exec(open(S+'/st/head.py').read())
HLSVG=re.search(r'<svg class="hl-bg".*?</svg>',open('/home/user/website/our-surf-lesson-locations.html').read(),re.S).group(0)
NV,SE,LI,OR,SU,ICE='#06222F','#028BBC','#4AC3CE','#F15A29','#FFC24A','#D8EEF2'
CSS="""
@font-face{font-family:L;src:url(file://SS/fonts/LuckiestGuy.ttf)}
body{margin:0;background:transparent}.c{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:F;color:#fff}
.seg{position:absolute;left:0;right:0;top:300px;text-align:center;opacity:0}
.k{font-family:F;font-weight:800;font-size:28px;letter-spacing:.2em;text-transform:uppercase;color:#D8EEF2;text-shadow:0 2px 10px rgba(0,0,0,.45);margin-bottom:24px}
.t{font-family:L;font-size:108px;line-height:1.04;letter-spacing:.01em;color:#fff;text-shadow:0 6px 0 #06222F,0 10px 26px rgba(0,0,0,.35)}
.s{display:inline-block;font-family:F;font-weight:800;font-size:38px;margin-top:30px;padding:12px 28px;border-radius:99px;background:rgba(6,34,47,.78);color:#fff}
.s b{color:#4AC3CE;font-weight:900}
.w{display:inline-block;transform-origin:50% 85%}
.hl{position:relative;display:inline-block;padding:.05em .28em .02em;margin:0 .05em;z-index:0;text-shadow:0 5px 0 #8a2d10}
.hl svg{position:absolute;top:0;left:0;width:100%;height:100%;z-index:-1}
.p{font-family:F;font-weight:900}
@keyframes segout{0%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-24px)}}
@keyframes pop{0%{opacity:0;transform:translateY(40px) scale(.7)}65%{opacity:1;transform:translateY(-6px) scale(1.06)}100%{opacity:1;transform:none}}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes reveal{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 -5% 0 0)}}
@keyframes bob{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-12px) rotate(3deg)}}
@keyframes rise{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
@keyframes tw{0%,100%{transform:scale(.4);opacity:.25}50%{transform:scale(1.1);opacity:1}}
@keyframes fly{from{transform:translateX(-500px) translateY(40px)}to{transform:translateX(1300px) translateY(-90px)}}
@keyframes flap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.6)}}
@keyframes slidein{0%{opacity:0;transform:translateX(260px) rotate(25deg)}70%{opacity:1;transform:translateX(-12px) rotate(-4deg)}100%{opacity:1;transform:none}}
@keyframes endin{from{opacity:0}to{opacity:1}}
@keyframes drop{0%{opacity:0;transform:translateY(-200px)}60%{opacity:1;transform:translateY(14px)}80%{transform:translateY(-6px)}100%{opacity:1;transform:none}}
@keyframes tick{0%{opacity:0;transform:translateY(120px) rotate(8deg) scale(.8)}65%{opacity:1;transform:translateY(-10px) rotate(-5deg) scale(1.03)}100%{opacity:1;transform:rotate(-3deg)}}
@keyframes sway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(-1deg) translateY(-6px)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes vis{from{opacity:1}to{opacity:1}}
""".replace('SS',S)
def anim(name,dur,delay,extra='both',ease='ease-out',it='1'):
    return '%s %.2fs %s %.2fs %s %s'%(name,dur,ease,delay,it,extra)
def words(text,t0,step=0.1,hlword=None):
    out=[];d=t0
    for w in text.split(' '):
        if w=='<br>': out.append('<br>');continue
        if hlword and w.startswith(hlword):
            out.append('<span class="w" style="animation:%s"><span class="hl">%s<span>%s</span></span></span>'%(anim('pop',.55,d,'both','cubic-bezier(.2,.8,.2,1)'),HLSVG.replace('class="hl-bg"','style="animation:%s"'%anim('wipe',.35,d+.2)),w))
        else:
            out.append('<span class="w" style="animation:%s">%s</span>'%(anim('pop',.55,d,'both','cubic-bezier(.2,.8,.2,1)'),w))
        d+=step
    return ' '.join(out).replace(' <br> ','<br>'),d
def star(x,y,sz,delay,c='#fff'):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;animation:%s" viewBox="0 0 20 20"><path fill="%s" d="M10 0C10.6 6.2 13.8 9.4 20 10C13.8 10.6 10.6 13.8 10 20C9.4 13.8 6.2 10.6 0 10C6.2 9.4 9.4 6.2 10 0Z"/></svg>'%(x,y,sz,sz,anim('tw',1.6,delay,'both','ease-in-out','infinite'),c)
def dood(k,style,color,a):
    s=re.sub(r'<svg class="doodle [^"]*"','<svg style="display:block;width:100%%;height:auto;color:%s"'%color,D[k],1)
    return '<div style="position:absolute;%s;animation:%s">%s</div>'%(style,a,s)
def gulls(t0,top,dur=6,w=200):
    g=re.sub(r'<svg class="doodle gulls"','<svg style="width:%dpx;height:auto;color:#fff;animation:%s"'%(w,anim('flap',.5,t0,'both','ease-in-out','infinite')),D['gulls'],1)
    return '<div style="position:absolute;left:0;top:%dpx;animation:%s">%s</div>'%(top,anim('fly',dur,t0,'both','linear'),g)
# v2 timeline (new edit): 0-2.5 Fistral | 2.5-5 paddle | 5-7.5 ride | 7.5-9.5 whitewater | 9.5-11 group walk | 11-12 Fistral close | 12-17 slow-mo cruise
SEG=[(0.12,2.4,'Stuck for <br> a gift?','gift?',None,None,None),
 (2.6,4.9,'Give them <br> a wave','wave','&#10022; This Christmas &#10022;',None,None),
 (5.1,7.4,'The moment <br> it clicks',None,None,None,
   lambda a:dood('wave','left:80px;top:1240px;width:300px',ICE,anim('reveal',.7,a+.5,'both','ease-in-out'))),
 (7.6,9.42,'All kit <br> included',None,None,'Valid for <b>12 months</b>',
   lambda a:dood('board','right:120px;top:1150px;width:110px',ICE,anim('slidein',.7,a+.3,'both','cubic-bezier(.2,.8,.2,1)')+','+anim('bob',2,a+1.0,'none','ease-in-out','infinite'))),
 (9.6,12.45,'Last-minute? <br> Sorted.','Sorted.',None,'Delivered <b>instantly</b> by email',None)]
body='<div style="position:absolute;left:0;right:0;top:0;height:950px;background:linear-gradient(180deg,rgba(6,34,47,.55),rgba(6,34,47,0))"></div>'
body+=gulls(2.9,620,6)
for a,b,txt,hw,kick,sub,extra in SEG:
    inner=''
    if kick: inner+='<div class="k" style="animation:%s">%s</div>'%(anim('rise',.4,a),kick)
    w,d=words(txt,a+(.15 if kick else 0),hlword=hw)
    inner+='<div class="t">%s</div>'%w.replace('PND','<span class="p">&pound;</span>')
    if sub: inner+='<div><div class="s" style="animation:%s">%s</div></div>'%(anim('rise',.4,d+.15),sub)
    st=star(140,250,30,a+.3)+star(910,240,24,a+.6)+star(970,640,18,a+.9)
    body+='<div class="seg" style="animation:%s,%s">%s%s</div>'%(anim('vis',.01,a,'forwards','linear'),anim('segout',.25,b-.25,'forwards','ease-in'),st,inner)
    if extra: body+='<div style="position:absolute;inset:0;opacity:0;animation:%s,%s">%s</div>'%(anim('vis',.01,a,'forwards','linear'),anim('segout',.25,b-.25,'forwards','ease-in'),extra(a))
# end card over last clip, translucent so the surfing continues behind
E0=12.5
wmk=WM.replace('<svg class="ft-mark"','<svg style="display:block;margin:0 auto 50px;width:440px;height:auto;animation:%s"'%anim('drop',.7,E0+.2),1)
w1,d1=words('Give the gift <br> of',E0+.55,step=.09)
w2,d2=words('surf',d1,hlword='surf')
TK='''<div style="display:inline-block;margin-top:56px;animation:%s,%s"><div style="position:relative;background:#EDF6F8;color:#06222F;border-radius:16px;border-top:10px solid #4AC3CE;padding:22px 110px 20px 34px;text-align:left;box-shadow:0 16px 36px rgba(0,0,0,.35)">
<div style="position:absolute;top:-10px;bottom:0;right:56px;width:22px;background:#F15A29"></div>
<div style="font-weight:600;font-size:20px;letter-spacing:.1em;text-transform:uppercase;color:#028BBC">Gift voucher</div>
<div style="font-weight:800;font-size:34px;margin-top:4px">Private surf lesson</div>
<div style="font-weight:900;font-size:62px;line-height:1;margin-top:6px;color:#028BBC;"><span style="font-size:24px;font-weight:600;color:#44616C;margin-right:6px">from</span>&pound;100</div></div></div>'''%(anim('tick',.7,d2+.15,'both','cubic-bezier(.2,.8,.2,1)'),anim('sway',2.4,d2+.9,'none','ease-in-out','infinite'))
end='<div style="position:absolute;inset:0;background:rgba(6,34,47,.84);animation:%s"></div>'%anim('endin',.45,E0)
end+='<div style="position:absolute;left:0;right:0;top:330px;text-align:center">'+wmk+'<div class="k" style="color:#FFC24A;animation:%s">&#10022; Still time before Christmas &#10022;</div><div class="t" style="font-size:104px">'%anim('rise',.4,E0+.5)+'%s %s</div>%s<div><div class="s" style="background:#F15A29;margin-top:56px;animation:%s,%s">Link in bio</div></div></div>'%(w1,w2,TK,anim('rise',.4,d2+.6),anim('pulse',1.1,d2+1.1,'none','ease-in-out','infinite'))
end+=star(150,330,28,E0+.5)+star(910,300,22,E0+.8)+star(960,1230,18,E0+1.1)+star(120,1180,16,E0+1.3)+gulls(E0+.3,240,4.5,170)
body+='<div style="position:absolute;inset:0;opacity:0;animation:%s">%s</div>'%(anim('vis',.01,E0,'forwards','linear'),end)
open(S+'/gv3/anim.html','w').write('<!doctype html><html><head><meta charset=utf-8><style>'+font+CSS+'</style></head><body><div class="c">'+body+'</div></body></html>')
