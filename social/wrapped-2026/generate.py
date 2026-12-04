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
N=10
def bars(i,c):
    return '<div style="position:absolute;left:40px;right:40px;top:34px;display:flex;gap:8px">'+''.join('<i style="flex:1;height:6px;border-radius:3px;background:%s;opacity:%s"></i>'%(c,'1' if j<=i else '.3') for j in range(N))+'</div>'
def blob(style,c): return '<div style="position:absolute;border-radius:50%%;background:%s;%s"></div>'%(c,style)
def slide(i,bg,fg,body,barc=None):
    return '<!doctype html><html><head><meta charset=utf-8><style>%s body{margin:0}.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:%s;color:%s;font-family:F}.k{font-weight:800;font-size:40px;letter-spacing:.02em}.big{font-weight:900;letter-spacing:-.04em;line-height:.85}.sub{font-weight:800;font-size:64px;line-height:1.02;letter-spacing:-.01em}.sm{font-weight:600;font-size:34px;line-height:1.3}.tag{position:absolute;left:70px;bottom:62px;font-weight:800;font-size:26px;letter-spacing:.16em;text-transform:uppercase;opacity:.75}</style></head><body><div class="c">%s%s<div class="tag">Blue Barrel Wrapped 2026</div></div></body></html>'%(font,bg,fg,bars(i,barc or fg),body)
NV,SE,LI,OR,SU,PA,PE='#06222F','#028BBC','#4AC3CE','#F15A29','#FFC24A','#D8EEF2','#FCC37E'
S_=[]
# 1 cover
S_.append(slide(0,NV,'#fff',blob('width:760px;height:760px;right:-260px;top:-180px',SE)+blob('width:560px;height:560px;right:-220px;bottom:-240px',OR)+blob('width:190px;height:190px;right:110px;top:640px',SU)+doo('gulls','left:430px;top:300px;width:220px','#fff')+wm('left:70px;top:110px;width:320px')+
 '<div style="position:absolute;left:70px;top:430px"><div class="big" style="font-size:210px;margin-top:20px">Our<br>2026</div><div class="big" style="font-size:190px;margin-top:10px">%s</div></div>'%(hl('Wrapped'))))
# 2 205 surfers
S_.append(slide(1,OR,'#fff',blob('width:700px;height:700px;right:-250px;bottom:-200px','#D94A1C')+doo('sun','right:90px;top:150px;width:200px',NV)+
 '<div style="position:absolute;left:70px;top:330px"><div class="sub">This year we<br>coached</div><div class="big" style="font-size:460px;margin:10px 0 0 -14px;color:%s">156</div><div class="sub">surfers</div></div>'%NV))
# 3 135 beginner lessons
S_.append(slide(2,LI,NV,blob('width:620px;height:620px;left:-240px;top:-200px','#7FD8DF')+doo('boards','right:110px;bottom:170px;width:210px',NV)+
 '<div style="position:absolute;left:70px;top:300px"><div class="big" style="font-size:460px;margin-left:-14px">114</div><div class="sub" style="margin-top:20px">lessons<br>taught</div><div class="sm" style="margin-top:34px;max-width:560px">That\'s a lot of<br>pop-ups.</div></div>'))
# 4 400 hours
S_.append(slide(3,NV,'#fff',blob('width:820px;height:820px;right:-320px;top:-260px',SE)+doo('wave','left:70px;bottom:150px;width:420px',LI)+
 '<div style="position:absolute;left:70px;top:280px"><div class="big" style="font-size:470px;margin-left:-16px;color:%s">228</div><div class="sub" style="margin-top:20px">hours in the<br>Atlantic</div></div>'%SU))
# 5 top beaches
rows=''.join('<div style="display:flex;align-items:baseline;gap:34px;padding:30px 0;border-top:4px solid %s"><span class="big" style="font-size:150px">%d</span><span class="sub" style="font-size:80px">%s</span></div>'%(NV,n,b) for n,b in ((1,'Gwithian'),(2,'South Fistral'),(3,'Towan')))
S_.append(slide(4,SU,NV,doo('palm','right:80px;top:120px;width:170px',NV)+
 '<div style="position:absolute;left:70px;right:70px;top:300px"><div class="sub" style="margin-bottom:40px">Our top<br>beaches</div>%s<div style="border-top:4px solid %s"></div></div>'%(rows,NV)))
# 6 August
S_.append(slide(5,SE,'#fff',blob('width:760px;height:760px;right:-300px;bottom:-400px',SU)+doo('sun','right:90px;top:230px;width:200px','#fff')+
 '<div style="position:absolute;left:70px;top:420px"><div class="sub">Busiest month</div><div class="big" style="font-size:250px;margin:24px 0 0 -8px">August</div><div class="sub" style="margin-top:80px;color:%s">was on repeat</div></div>'%NV))
# 7 March coldest
S_.append(slide(6,PA,NV,blob('width:700px;height:700px;right:-260px;top:-240px','#B9E3EA')+doo('fin','left:70px;bottom:150px;width:190px',NV)+
 '<div style="position:absolute;left:70px;top:340px"><div class="sub">Coldest session</div><div class="big" style="font-size:300px;margin:24px 0 0 -10px;color:%s">March</div><div class="sm" style="margin-top:30px">And we were still out there.</div></div>'%SE))
# 8 Yeeew
S_.append(slide(7,NV,'#fff',blob('width:520px;height:520px;left:-260px;top:-300px',OR)+blob('width:420px;height:420px;right:-120px;bottom:120px',SE)+doo('gulls','right:90px;top:200px;width:240px','#fff')+
 '<div style="position:absolute;left:70px;right:70px;top:470px"><div class="sub">Most-said phrase</div><div class="big" style="font-size:250px;margin-top:50px">%s</div></div>'%hl('Yeeew!',SU,NV)))
# 9 reviews
S_.append(slide(8,PE,NV,doo('board','right:110px;top:150px;width:90px',NV)+
 '<div style="position:absolute;left:70px;right:70px;top:310px"><div class="big" style="font-size:340px;margin-left:-12px;color:%s">80+</div><div class="sub" style="margin-top:20px">five-star reviews</div><div style="margin-top:48px;padding-top:34px;border-top:4px solid %s"><div style="font-weight:800;font-size:36px;line-height:1.3">&ldquo;Had a great time out in the water with Jack. He has extensive knowledge of the Cornish waves and has all the equipment you need to keep warm in the colder water. Would definitely recommend.&rdquo;</div><div class="sm" style="margin-top:16px">&#9733;&#9733;&#9733;&#9733;&#9733;</div></div></div>'%(OR,NV)))
# 10 outro
S_.append(slide(9,LI,NV,blob('width:800px;height:800px;right:-300px;bottom:-300px','#fff')+doo('van','right:80px;bottom:150px;width:340px',NV)+wm('left:70px;top:120px;width:300px')+
 '<div style="position:absolute;left:70px;right:70px;top:400px"><div class="big" style="font-size:150px">Thanks for<br>an epic</div><div class="big" style="font-size:150px;margin-top:10px">%s</div><div class="sub" style="font-size:54px;margin-top:50px">See you in the water<br>in 2027.</div><div class="sm" style="margin-top:28px">Gift vouchers &rarr; link in bio</div></div>'%hl('2026')))
for i,h in enumerate(S_): open(S+'/w/s%02d.html'%(i+1),'w').write(h)
print(len(S_))
