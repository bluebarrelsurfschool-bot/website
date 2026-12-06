exec(open(S+'/st/body.py').read().split('P=[]')[0])
PH='/home/user/website/social/photo-gwithian-summer-lesson.jpg'
def ph(x): return '<div style="position:absolute;inset:0;background:url(file://%s) %dpx 0/2878px 1920px no-repeat"></div>'%(PH,x)
KN='<div class="kick" style="color:%s">&#10022; Christmas gift vouchers &#10022;</div>'
Q=[]
# 1 hook: woman centred
Q.append(page(NV,NV,ph(-880)+'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.35) 0%,rgba(255,255,255,0) 40%)"></div>'+stars([(870,300,30,.95),(970,480,20,.85),(140,520,18,.85)],c=OR)+
 '<div style="position:absolute;left:0;right:0;top:250px;text-align:center">'+wm('position:static;display:block;margin:0 auto 26px;width:260px').replace('#FCC37E','#06222F')+KN%NV+'<div class="big" style="font-size:118px;margin-top:24px">Stuck for a<br>Christmas %s</div></div>'%hl('gift?'),foot=''))
# 2 prices (reuse)
rows=''.join('<div style="display:flex;align-items:baseline;justify-content:space-between;padding:22px 0;border-top:3px solid #B3D5DD"><span style="font-weight:800;font-size:44px">%s</span><span style="font-weight:900;font-size:96px;letter-spacing:-.03em;color:#028BBC">&pound;%s</span></div>'%(a,b) for a,b in (('For one','100'),('For two','130'),('Family of four','190')))
inner='<span class="tag">Private 2-hour surf lesson</span><div style="margin-top:20px;max-width:740px">%s</div><div class="bot">All kit included &middot; delivered instantly &middot; valid 12 months</div>'%rows
Q.append(page(LI,NV,doo('boards','left:90px;top:300px;width:130px',NV)+stars([(880,330,26,.9),(980,470,18,.7)],c=OR)+
 '<div style="position:absolute;left:70px;right:70px;top:620px">'+KN%NV+'<div class="sub" style="margin-top:20px">Pick their voucher</div></div>'+ticket('left:60px;right:60px;top:860px;transform:rotate(-2deg)',inner,'#4AC3CE',96)))
# 3 CTA: lighthouse crop
inner3='<span class="tag">Gift voucher</span><div style="font-weight:800;font-size:42px;margin:16px 0 6px">Private surf lesson</div><div style="font-weight:900;font-size:90px;line-height:1;color:#028BBC"><span style="font-size:30px;font-weight:600;color:#44616C;margin-right:8px">from</span>&pound;100</div><div class="bot">Delivered instantly &middot; valid 12 months</div>'
Q.append(page(NV,NV,ph(-1700)+'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.35) 0%,rgba(255,255,255,0) 35%)"></div>'+stars([(150,300,26,.95),(960,330,18,.85),(80,520,16,.8)],c=OR)+
 '<div style="position:absolute;left:0;right:0;top:300px;text-align:center">'+KN%NV+'<div class="big" style="font-size:150px;margin-top:26px">Give them<br>a %s</div></div>'%hl('wave')+
 ticket('left:170px;right:170px;top:1000px;transform:rotate(-3deg)',inner3,'#7fb7c9',96)+
 '<div style="position:absolute;left:0;right:0;top:1420px;text-align:center"><span style="display:inline-block;background:#06222F;color:#fff;border-radius:99px;padding:14px 30px;font-weight:800;font-size:36px">Tap the link below &darr;</span></div>',foot=''))
for i,h in enumerate(Q): open(S+'/st/q%02d.html'%(i+1),'w').write(h)
