import sys,re
S=sys.argv[1]; W='/home/user/website/'
loc=open(W+'our-surf-lesson-locations.html').read(); sl=open(W+'surf-lessons.html').read(); gw=open(W+'private-surf-lessons-gwithian.html').read()
def d(src,cls): return re.search(r'<svg class="doodle %s".*?</svg>'%cls,src,re.S).group(0)
D={'gulls':d(loc,'gulls'),'palm':d(loc,'palm'),'van':d(loc,'van'),'boards':d(sl,'boards'),'fin':d(sl,'fin'),'wave':d(sl,'wave2'),'sun':d(gw,'sun'),'board':d(gw,'board')}
HL=re.search(r'<svg class="hl-bg".*?</svg>',loc,re.S).group(0)
WM=re.search(r'<svg class="ft-mark".*?</svg>',open(W+'footer.html').read(),re.S).group(0)
def doo(k,style,color):
    s=D[k]; s=re.sub(r'<svg class="doodle [^"]*"','<svg style="position:absolute;height:auto;color:%s;%s"'%(color,style),s,1); return s
def wm(style): return WM.replace('<svg class="ft-mark"','<svg style="position:absolute;height:auto;%s"'%style,1)
def hl(word,color='#F15A29',tc='#fff'):
    h=HL.replace('class="hl-bg"','style="position:absolute;top:0;left:0;width:100%;height:100%;z-index:-1"').replace('fill="#F15A29"','fill="%s"'%color)
    return '<span style="position:relative;display:inline-block;padding:.02em .25em .08em;transform:rotate(-2deg);z-index:0;color:%s">%s<span>%s</span></span>'%(tc,h,word)
font=''.join('@font-face{font-family:F;font-weight:%s;src:url(file://%s/fonts/Figtree_wght_%s_.ttf)}'%(w,S,w) for w in (400,600,800,900))
NV,SE,LI,OR,SU,PA,PE='#06222F','#028BBC','#4AC3CE','#F15A29','#FFC24A','#D8EEF2','#FCC37E'
PHOTO='/home/user/website/social/post1-gift-vouchers-clean.png'
def star(x,y,sz,o,c='#fff'):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;opacity:%.2f" viewBox="0 0 20 20"><path fill="%s" d="M10 0C10.6 6.2 13.8 9.4 20 10C13.8 10.6 10.6 13.8 10 20C9.4 13.8 6.2 10.6 0 10C6.2 9.4 9.4 6.2 10 0Z"/></svg>'%(x,y,sz,sz,o,c)
def stars(lst,c='#fff'): return ''.join(star(*a,c=c) for a in lst)
def blob(style,c): return '<div style="position:absolute;border-radius:50%%;background:%s;%s"></div>'%(c,style)
CSS="""body{margin:0}.c{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:F}
.big{font-weight:900;letter-spacing:-.04em;line-height:.88}.sub{font-weight:800;font-size:64px;line-height:1.04;letter-spacing:-.01em}.sm{font-weight:600;font-size:36px;line-height:1.3}
.kick{font-weight:800;font-size:28px;letter-spacing:.16em;text-transform:uppercase}
.foot{position:absolute;left:0;right:0;bottom:300px;text-align:center;font-weight:800;font-size:26px;letter-spacing:.14em;text-transform:uppercase;opacity:.85}
.tw{position:absolute}.t{position:relative;background:#EDF6F8;border-radius:18px;border-top:12px solid #4AC3CE;padding:30px 34px 26px;color:#06222F;overflow:hidden;box-shadow:0 18px 40px rgba(6,34,47,.3)}
.t .tag{display:inline-block;border:2px solid #4AC3CE;background:rgba(74,195,206,.18);border-radius:99px;padding:5px 16px;font-weight:600;font-size:20px;letter-spacing:.08em;text-transform:uppercase}
.t .bot{position:relative;z-index:1;background:#EDF6F8;margin-top:18px;padding-top:16px;border-top:3px dashed #B3D5DD;font-weight:600;font-size:24px;color:#44616C}
.t .bot:before,.t .bot:after{content:"";position:absolute;top:-19px;width:34px;height:34px;border-radius:50%;background:var(--notch)}
.t .bot:before{left:-51px}.t .bot:after{right:-51px}
.rib{position:absolute;top:0;right:70px;width:26px;background:#F15A29}
"""
BOW='<svg style="position:absolute;top:-46px;right:26px;width:116px;height:auto;z-index:3;filter:drop-shadow(0 2px 3px rgba(0,0,0,.25))" viewBox="0 0 86 56"><path fill="#F15A29" d="M43 26C34 8 14 0 6 8C-2 16 10 30 43 28ZM43 26C52 8 72 0 80 8C88 16 76 30 43 28Z"/><path fill="#C9441B" d="M43 26C36 14 22 8 14 12C22 12 34 18 43 28ZM43 26C50 14 64 8 72 12C64 12 52 18 43 28Z"/><circle cx="43" cy="27" r="7" fill="#C9441B"/><path fill="#F15A29" d="M38 30L28 54L36 50L42 56L43 32ZM48 30L58 54L50 50L44 56L43 32Z"/></svg>'
def ticket(style,inner,notch,ribbottom):
    return '<div class="tw" style="%s"><div class="t" style="--notch:%s"><div class="rib" style="bottom:%dpx"></div>%s</div>%s</div>'%(style,notch,ribbottom,inner,BOW)
def page(bg,fg,body,foot='Give them a wave this Christmas'):
    return '<!doctype html><html><head><meta charset=utf-8><style>'+font+CSS+'</style></head><body><div class="c" style="background:%s;color:%s">%s<div class="foot">%s</div></div></body></html>'%(bg,fg,body,foot)
def photo(pos='-360px 0'):
    return '<div style="position:absolute;inset:0;background:url(file://%s) %s/1536px 1920px no-repeat"></div>'%(PHOTO,pos)
KICK='<div class="kick" style="color:%s">&#10022; Christmas gift vouchers &#10022;</div>'
P=[]
P.append(page(NV,'#fff',photo()+'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,34,47,.75) 0%,rgba(6,34,47,.35) 45%,rgba(6,34,47,0) 60%)"></div>'+stars([(860,330,30,.9),(980,520,20,.7),(120,560,18,.7),(200,250,16,.6)])+wm('left:390px;top:270px;width:300px')+
 '<div style="position:absolute;left:0;right:0;top:470px;text-align:center">'+KICK%SU+'<div class="big" style="font-size:132px;margin-top:30px">Stuck for a<br>Christmas</div><div class="big" style="font-size:150px;margin-top:16px">%s</div></div>'%hl('gift?'),foot=''))
P.append(page(OR,'#fff',blob('width:760px;height:760px;right:-280px;bottom:-200px','#D94A1C')+stars([(880,380,24,.8),(140,1420,18,.6)])+doo('board','right:120px;top:300px;width:100px',NV)+
 '<div style="position:absolute;left:70px;right:70px;top:560px"><div class="big" style="font-size:190px">Skip the<br>socks.</div><div class="big" style="font-size:190px;margin-top:50px;color:%s">Gift a<br>wave.</div></div>'%NV))
rows=''.join('<div style="display:flex;align-items:baseline;justify-content:space-between;padding:22px 0;border-top:3px solid #B3D5DD"><span style="font-weight:800;font-size:44px">%s</span><span style="font-weight:900;font-size:96px;letter-spacing:-.03em;color:#028BBC">&pound;%s</span></div>'%(a,b) for a,b in (('For one','100'),('For two','130'),('Family of four','190')))
inner='<span class="tag">Private 2-hour surf lesson</span><div style="margin-top:20px;max-width:740px">%s</div><div class="bot">All kit included &middot; delivered instantly &middot; valid 12 months</div>'%rows
P.append(page(LI,NV,doo('boards','left:90px;top:300px;width:130px',NV)+stars([(880,330,26,.9),(980,470,18,.7)],c=OR)+
 '<div style="position:absolute;left:70px;right:70px;top:620px">'+KICK%NV+'<div class="sub" style="margin-top:20px">Pick their voucher</div></div>'+ticket('left:60px;right:60px;top:860px;transform:rotate(-2deg)',inner,'#4AC3CE',96)))
P.append(page(SU,NV,blob('width:700px;height:700px;left:-260px;top:-220px','#FFD47A')+doo('sun','right:100px;top:300px;width:200px',NV)+stars([(150,1450,20,.7)],c=OR)+
 '<div style="position:absolute;left:70px;right:70px;top:640px"><div class="sub">Delivered in</div><div class="big" style="font-size:236px;margin:14px 0 0 -8px">minutes</div><div class="sm" style="margin-top:50px;max-width:860px">Buy online and the PDF voucher lands in your inbox straight away. Print it, wrap it, done.</div></div>'))
P.append(page(NV,'#fff',blob('width:820px;height:820px;right:-320px;top:-220px',SE)+doo('wave','left:70px;bottom:400px;width:380px',LI)+stars([(860,980,24,.8),(960,1160,16,.6)])+
 '<div style="position:absolute;left:70px;top:520px"><div class="sub">Valid for</div><div class="big" style="font-size:500px;margin-left:-18px;color:%s">12</div><div class="sub">months</div><div class="sm" style="margin-top:34px;max-width:720px;color:#C9DDE2">They pick the date. Summer waves, if they&rsquo;d rather.</div></div>'%SU))
inner6='<span class="tag">Gift voucher</span><div style="font-weight:800;font-size:42px;margin:16px 0 6px">Private surf lesson</div><div style="font-weight:900;font-size:90px;line-height:1;color:#028BBC"><span style="font-size:30px;font-weight:600;color:#44616C;margin-right:8px">from</span>&pound;100</div><div class="bot">Delivered instantly &middot; valid 12 months</div>'
P.append(page(NV,'#fff',photo('-360px 0')+'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,34,47,.8) 0%,rgba(6,34,47,.45) 55%,rgba(6,34,47,.1) 75%)"></div>'+stars([(880,300,26,.9),(150,420,18,.7),(980,560,16,.6)])+
 '<div style="position:absolute;left:0;right:0;top:300px;text-align:center">'+KICK%SU+'<div class="big" style="font-size:150px;margin-top:26px">Give them<br>a %s</div></div>'%hl('wave')+
 ticket('left:170px;right:170px;top:820px;transform:rotate(-3deg)',inner6,'#33505c',96)+
 '<div style="position:absolute;left:0;right:0;top:1250px;text-align:center;font-weight:800;font-size:40px">Tap the link below &darr;</div>',foot=''))
P.append(page(OR,'#fff',blob('width:800px;height:800px;right:-300px;top:-200px','#D94A1C')+blob('width:460px;height:460px;left:-180px;bottom:-120px',SU)+stars([(860,820,26,.85),(980,1000,18,.7),(130,420,20,.7)])+doo('gulls','right:100px;top:330px;width:220px','#fff')+
 '<div style="position:absolute;left:70px;right:70px;top:560px"><div class="big" style="font-size:190px">Forgot<br>someone?</div><div class="big" style="font-size:170px;margin-top:40px">%s</div><div class="sub" style="font-size:54px;margin-top:56px;color:%s">Surf lesson gift vouchers,<br>delivered by email in minutes.</div><div class="sm" style="margin-top:26px;color:%s">From &pound;100 &middot; valid 12 months</div></div>'%(hl('Sorted.',NV,'#fff'),NV,NV)))
for i,h in enumerate(P): open(S+'/st/s%02d.html'%(i+1),'w').write(h)
