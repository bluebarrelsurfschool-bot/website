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
N=6
def bars(i,c):
    return '<div style="position:absolute;left:40px;right:40px;top:34px;display:flex;gap:8px">'+''.join('<i style="flex:1;height:6px;border-radius:3px;background:%s;opacity:%s"></i>'%(c,'1' if j<=i else '.3') for j in range(N))+'</div>'
def blob(style,c): return '<div style="position:absolute;border-radius:50%%;background:%s;%s"></div>'%(c,style)
def slide(i,bg,fg,body,barc=None):
    return '<!doctype html><html><head><meta charset=utf-8><style>%s body{margin:0}.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:%s;color:%s;font-family:F}.k{font-weight:800;font-size:40px;letter-spacing:.02em}.big{font-weight:900;letter-spacing:-.04em;line-height:.85}.sub{font-weight:800;font-size:64px;line-height:1.02;letter-spacing:-.01em}.sm{font-weight:600;font-size:34px;line-height:1.3}.tag{position:absolute;left:70px;bottom:62px;font-weight:800;font-size:26px;letter-spacing:.16em;text-transform:uppercase;opacity:.75}</style></head><body><div class="c">%s%s<div class="tag">Blue Barrel &middot; Gift vouchers</div></div></body></html>'%(font,bg,fg,bars(i,barc or fg),body)
NV,SE,LI,OR,SU,PA,PE='#06222F','#028BBC','#4AC3CE','#F15A29','#FFC24A','#D8EEF2','#FCC37E'

def star(x,y,sz,o,c='#fff'):
    return '<svg style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;opacity:%.2f" viewBox="0 0 20 20"><path fill="%s" d="M10 0C10.6 6.2 13.8 9.4 20 10C13.8 10.6 10.6 13.8 10 20C9.4 13.8 6.2 10.6 0 10C6.2 9.4 9.4 6.2 10 0Z"/></svg>'%(x,y,sz,sz,o,c)
def stars(lst,c='#fff'): return ''.join(star(*a,c=c) for a in lst)
S_=[]
# 1 cover
S_.append(slide(0,NV,'#fff',blob('width:720px;height:720px;right:-320px;top:-260px',SE)+blob('width:520px;height:520px;right:-240px;bottom:-260px',OR)+stars([(560,180,30,.9),(980,600,22,.7),(120,560,18,.6),(560,1020,26,.8),(300,1120,16,.6)])+wm('left:70px;top:110px;width:300px')+doo('gulls','right:110px;top:640px;width:200px','#fff')+
 '<div style="position:absolute;left:70px;right:70px;top:380px"><div class="big" style="font-size:150px;line-height:.92">Stuck for a<br>Christmas</div><div class="big" style="font-size:170px;margin-top:18px">%s</div></div>'%hl('gift?')))
# 2 skip the socks
S_.append(slide(1,OR,'#fff',blob('width:700px;height:700px;right:-260px;bottom:-220px','#D94A1C')+doo('board','right:110px;top:150px;width:90px',NV)+
 '<div style="position:absolute;left:70px;right:70px;top:360px"><div class="big" style="font-size:180px">Skip the<br>socks.</div><div class="big" style="font-size:180px;margin-top:40px;color:%s">Gift a<br>wave.</div></div>'%NV))
# 3 prices
rows=''.join('<div style="display:flex;align-items:baseline;justify-content:space-between;padding:26px 0;border-top:4px solid %s"><span class="sub" style="font-size:58px">%s</span><span class="big" style="font-size:150px">&pound;%s</span></div>'%(NV,a,b) for a,b in (('For one','100'),('For two','130'),('Family of four','190')))
S_.append(slide(2,LI,NV,doo('boards','right:90px;top:120px;width:150px',NV)+
 '<div style="position:absolute;left:70px;right:70px;top:300px"><div class="sub" style="margin-bottom:34px">A private 2-hour<br>surf lesson</div>%s<div style="border-top:4px solid %s"></div><div class="sm" style="margin-top:22px">All kit included.</div></div>'%(rows,NV)))
# 4 instant
S_.append(slide(3,SU,NV,blob('width:620px;height:620px;left:-240px;top:-220px','#FFD47A')+doo('sun','right:90px;top:150px;width:190px',NV)+
 '<div style="position:absolute;left:70px;right:70px;top:380px"><div class="sub">Delivered in</div><div class="big" style="font-size:236px;margin:10px 0 0 -8px">minutes</div><div class="sm" style="margin-top:40px;max-width:820px">Buy online and the PDF voucher lands in your inbox straight away. Print it, wrap it, done.</div></div>'))
# 5 12 months
S_.append(slide(4,NV,'#fff',blob('width:820px;height:820px;right:-320px;top:-260px',SE)+doo('wave','left:70px;bottom:150px;width:400px',LI)+
 '<div style="position:absolute;left:70px;top:300px"><div class="sub">Valid for</div><div class="big" style="font-size:470px;margin:0 0 0 -16px;color:%s">12</div><div class="sub">months</div><div class="sm" style="margin-top:30px;max-width:700px;color:#C9DDE2">They pick the date. Summer waves, if they&rsquo;d rather.</div></div>'%SU))
# 6 CTA
S_.append(slide(5,LI,NV,blob('width:800px;height:800px;right:-300px;bottom:-300px','#fff')+stars([(880,160,30,.9),(980,330,20,.7),(760,90,16,.6)],c=OR)+doo('van','right:80px;bottom:150px;width:340px',NV)+wm('left:70px;top:110px;width:300px')+
 '<div style="position:absolute;left:70px;right:70px;top:380px"><div class="big" style="font-size:160px">Give them<br>a %s</div><div class="sub" style="font-size:52px;margin-top:50px">Surf lesson gift vouchers</div><div class="sm" style="margin-top:14px">bluebarrelsurf.co.uk/gift-vouchers</div><div class="sm" style="margin-top:6px;font-weight:800">Link in bio</div></div>'%hl('wave')))
for i,h in enumerate(S_): open(S+'/gv/g%02d.html'%(i+1),'w').write(h)
# last-minute single (no bars)
lm=slide(0,OR,'#fff',blob('width:760px;height:760px;right:-280px;top:-240px','#D94A1C')+blob('width:420px;height:420px;right:-160px;bottom:-180px',SU)+stars([(860,520,26,.85),(980,700,18,.7),(130,250,20,.7)])+doo('gulls','right:100px;top:200px;width:220px','#fff')+
 '<div style="position:absolute;left:70px;right:70px;top:330px"><div class="big" style="font-size:190px">Forgot<br>someone?</div><div class="big" style="font-size:170px;margin-top:40px">%s</div><div class="sub" style="font-size:52px;margin-top:50px;color:%s">Surf lesson gift vouchers,<br>delivered by email in minutes.</div><div class="sm" style="margin-top:24px;color:%s">From &pound;100 &middot; valid 12 months &middot; link in bio</div></div>'%(hl('Sorted.',NV,'#fff'),NV,NV))
lm=lm.replace(bars(0,'#fff'),'')
open(S+'/gv/lastminute.html','w').write(lm)
