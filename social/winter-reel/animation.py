import sys,re,html
S=sys.argv[1]
exec(open(S+'/st/head.py').read())
HLSVG=re.search(r'<svg class="hl-bg".*?</svg>',open('/home/user/website/our-surf-lesson-locations.html').read(),re.S).group(0)
CSS="""
@font-face{font-family:L;src:url(file://SS/fonts/LuckiestGuy.ttf)}
body{margin:0;background:transparent}.c{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:F;color:#fff}
.seg{position:absolute;left:0;right:0;top:300px;text-align:center;opacity:0}
.k{font-family:F;font-weight:800;font-size:30px;letter-spacing:.18em;text-transform:uppercase;color:#FFC24A;text-shadow:0 2px 10px rgba(0,0,0,.45);margin-bottom:26px}
.t{font-family:L;font-size:112px;line-height:1.02;letter-spacing:.01em;color:#fff;text-shadow:0 7px 0 #06222F,0 10px 26px rgba(0,0,0,.35)}
.s{font-family:F;font-weight:800;font-size:42px;margin-top:28px;text-shadow:0 2px 12px rgba(0,0,0,.55)}
.w{display:inline-block;transform-origin:50% 80%}
.hl{position:relative;display:inline-block;padding:.05em .28em .02em;margin:0 .05em;z-index:0;text-shadow:0 5px 0 #8a2d10}
.hl svg{position:absolute;top:0;left:0;width:100%;height:100%;z-index:-1}
@keyframes segin{from{opacity:1}to{opacity:1}}
@keyframes segout{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.8) translateY(-30px)}}
@keyframes pop{0%{opacity:0;transform:scale(.2) rotate(-12deg)}60%{opacity:1;transform:scale(1.18) rotate(4deg)}80%{transform:scale(.94) rotate(-2deg)}100%{opacity:1;transform:scale(1) rotate(0)}}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes wig{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg) scale(1.04)}}
@keyframes rise{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
@keyframes tw{0%,100%{transform:scale(.4);opacity:.3}50%{transform:scale(1.15);opacity:1}}
@keyframes fly{from{transform:translateX(-500px) translateY(40px)}to{transform:translateX(1300px) translateY(-80px)}}
@keyframes flap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.6)}}
@keyframes endin{from{transform:translateY(100%)}to{transform:none}}
@keyframes drop{0%{opacity:0;transform:translateY(-260px)}60%{opacity:1;transform:translateY(20px)}80%{transform:translateY(-8px)}100%{opacity:1;transform:none}}
@keyframes drive{0%{transform:translateX(-900px)}70%{transform:translateX(30px)}85%{transform:translateX(-10px) rotate(-1deg)}100%{transform:none}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
@keyframes vis{from{opacity:1}to{opacity:1}}
""".replace('SS',S)
def anim(name,dur,delay,extra='both',ease='ease-out',it='1'):
    return '%s %.2fs %s %.2fs %s %s'%(name,dur,ease,delay,it,extra)
def words(text,t0,step=0.11,hlword=None):
    out=[];d=t0
    for w in text.split(' '):
        if w=='<br>': out.append('<br>');continue
        if hlword and w.startswith(hlword):
            out.append('<span class="w" style="animation:%s,%s"><span class="hl" style="animation:%s">%s<span>%s</span></span></span>'%(anim('pop',.5,d),anim('wig',1.1,d+.6,'none','ease-in-out','infinite'),'none',HLSVG.replace('class="hl-bg"','style="animation:%s"'%anim('wipe',.35,d+.15)),w))
        else:
            out.append('<span class="w" style="animation:%s">%s</span>'%(anim('pop',.5,d),w))
        d+=step
    return ' '.join(out).replace(' <br> ','<br>'),d
def star(x,y,sz,delay,c='#fff'):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;animation:%s" viewBox="0 0 20 20"><path fill="%s" d="M10 0C10.6 6.2 13.8 9.4 20 10C13.8 10.6 10.6 13.8 10 20C9.4 13.8 6.2 10.6 0 10C6.2 9.4 9.4 6.2 10 0Z"/></svg>'%(x,y,sz,sz,anim('tw',1.4,delay,'both','ease-in-out','infinite'),c)
def gulls(t0,top,dur=6):
    g=re.sub(r'<svg class="doodle gulls"','<svg style="width:200px;height:auto;color:#fff;animation:%s"'%anim('flap',.5,t0,'both','ease-in-out','infinite'),D['gulls'],1)
    return '<div style="position:absolute;left:0;top:%dpx;animation:%s">%s</div>'%(top,anim('fly',dur,t0,'both','linear'),g)
SEG=[(0.2,2.9,'Fresh, brisk <br> mornings',None,'&#10022; Winter in Cornwall &#10022;',None),
 (3.1,5.9,'Seeking <br> shelter&hellip;',None,None,None),
 (6.1,8.5,'&hellip;searching <br> for waves','waves',None,None),
 (8.75,11.6,'No crowds.',None,None,'Just us and the Atlantic.'),
 (11.8,13.75,'Private <br> lessons',None,None,'all winter long'),
 (13.95,16.8,'10am &amp; 1pm',None,None,'November to March'),
 (17.0,19.8,'Winter waves <br> are waiting','waiting',None,None)]
body='<div style="position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(6,34,47,.5),rgba(6,34,47,0))"></div>'
body+=gulls(0.6,560,7)
for a,b,txt,hw,kick,sub in SEG:
    inner=''
    if kick: inner+='<div class="k" style="animation:%s">%s</div>'%(anim('rise',.4,a),kick)
    w,d=words(txt,a+(.15 if kick else 0),hlword=hw)
    inner+='<div class="t">%s</div>'%w
    if sub: inner+='<div class="s" style="animation:%s">%s</div>'%(anim('rise',.4,d+.1),sub)
    stars=star(140,250,34,a+.3)+star(900,230,26,a+.6)+star(960,620,20,a+.9)
    body+='<div class="seg" style="animation:%s,%s">%s%s</div>'%(anim('vis',.01,a,'forwards','linear'),anim('segout',.25,b-.25,'forwards','ease-in'),stars,inner)
# end card
E0=19.85
wm=WM.replace('<svg class="ft-mark"','<svg style="display:block;margin:0 auto 60px;width:520px;height:auto;animation:%s"'%anim('drop',.7,E0+.25),1)
van=re.sub(r'<svg class="doodle van[^"]*"','<svg style="width:400px;height:auto;color:#4AC3CE"',D['van'],1)
w1,d1=words('Private surf <br> lessons all',E0+.7,step=.1)
w2,d2=words('year&nbsp;round',d1,step=.12,hlword='year')
end='<div style="position:absolute;inset:0;background:rgba(6,34,47,.995);animation:%s"></div>'%anim('endin',.45,E0,'both','cubic-bezier(.2,.8,.2,1)')
end+='<div style="position:absolute;left:0;right:0;top:400px;text-align:center">'+wm+'<div class="t" style="font-size:100px">%s %s</div><div class="s" style="color:#FFC24A;margin-top:46px;animation:%s,%s"><span style="display:inline-block">Book now &middot; link in bio</span></div></div>'%(w1,w2,anim('rise',.4,d2+.2),anim('pulse',1.0,d2+.7,'none','ease-in-out','infinite'))
end+='<div style="position:absolute;left:340px;top:1260px;animation:%s">%s</div>'%(anim('drive',1.0,E0+.5,'both','ease-out'),van)
end+=star(150,330,30,E0+.5)+star(900,300,24,E0+.8)+star(980,1150,18,E0+1.1)+gulls(E0+.3,240,4)
body+='<div style="position:absolute;inset:0;opacity:0;animation:%s">%s</div>'%(anim('vis',.01,E0,'forwards','linear'),end)
open(S+'/vid/anim.html','w').write('<!doctype html><html><head><meta charset=utf-8><style>'+font+CSS+'</style></head><body><div class="c">'+body+'</div></body></html>')
