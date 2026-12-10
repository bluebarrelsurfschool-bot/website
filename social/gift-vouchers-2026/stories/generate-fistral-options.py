exec(open(S+'/st/body4.py').read().split('TAG=')[0])
SK=stars([(900,300,30,.95),(990,470,20,.85),(80,560,18,.8),(160,300,14,.7)])
# A: receipt
row=lambda a,b:'<div style="display:flex;justify-content:space-between;padding:3px 0"><span>%s</span><span style="font-weight:800">%s</span></div>'%(a,b)
REC="""<div style="position:absolute;left:300px;top:575px;width:500px;transform:rotate(3deg);filter:drop-shadow(0 16px 30px rgba(6,34,47,.35))">
<div style="background:#fff;color:#06222F;padding:26px 34px 34px;font-weight:600;font-size:24px;-webkit-mask:linear-gradient(#000,#000) top/100% calc(100% - 18px) no-repeat,radial-gradient(circle at 50% 100%,transparent 9px,#000 10px) bottom/28px 18px repeat-x">
<div style="text-align:center;font-weight:900;font-size:25px;letter-spacing:.04em">BLUE BARREL SURF SCHOOL</div>
<div style="text-align:center;font-size:20px;letter-spacing:.14em;color:#44616C;margin:4px 0 10px">GIFT VOUCHER &middot; RECEIPT</div>
<div style="border-top:3px dashed #B3D5DD;padding-top:10px">"""+row('2-hr private lesson','&pound;100')+row('Wetsuit &amp; board','incl.')+row('Laughs','FREE')+row('Wipeouts','FREE')+row('Bragging rights','FREE')+"""</div>
<div style="border-top:3px dashed #B3D5DD;margin-top:10px;padding-top:12px;display:flex;justify-content:space-between;align-items:baseline"><span style="font-weight:900;font-size:34px">TOTAL</span><span style="font-weight:900;font-size:54px;color:#028BBC;letter-spacing:-.02em">&pound;100</span></div>
<div style="text-align:center;font-size:20px;color:#44616C;margin-top:8px">Valid 12 months &middot; delivered instantly</div></div></div>"""
A=page(NV,'#fff',bg+main+SK+
 '<div style="position:absolute;left:0;right:0;top:250px;text-align:center">'+KICK%'#fff'+'<div class="big" style="font-size:112px;margin-top:22px;text-shadow:0 4px 24px rgba(6,34,47,.25)">Wipeouts are<br>%s</div></div>'%hl('on the house')+
 doo('gulls','left:60px;top:700px;width:170px','#fff')+REC+
 '<div style="position:absolute;left:46px;top:1236px;transform:rotate(-4deg)"><span style="display:inline-block;background:#F15A29;color:#fff;border-radius:99px;padding:12px 26px;font-weight:800;font-size:30px;box-shadow:0 8px 20px rgba(0,0,0,.25)">Link in bio &rarr;</span></div>',foot='')
open(S+'/st/optA.html','w').write(A)
# B: not a proposal
inner='<span class="tag">Gift voucher</span><div style="font-weight:800;font-size:36px;margin:14px 0 4px">Private surf lesson</div><div style="font-weight:900;font-size:80px;line-height:1;color:#028BBC"><span style="font-size:28px;font-weight:600;color:#44616C;margin-right:8px">from</span>&pound;100</div><div class="bot">Valid 12 months &middot; link in bio</div>'
ARROW='<svg style="position:absolute;left:150px;top:880px;width:260px;height:330px;overflow:visible" viewBox="0 0 260 330"><path d="M60 0 C-10 90 20 200 200 300" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M150 300 L205 303 L188 252" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
B=page(NV,'#fff',bg+main+SK+
 '<div style="position:absolute;left:0;right:0;top:250px;text-align:center">'+KICK%'#fff'+'<div class="big" style="font-size:118px;margin-top:22px;text-shadow:0 4px 24px rgba(6,34,47,.25)">Not a proposal.</div><div class="big" style="font-size:92px;margin-top:22px">Just the %s</div><div class="big" style="font-size:92px;margin-top:10px">they\'ll say yes to</div></div>'%hl('Christmas gift')+
 ARROW+'<div style="position:absolute;left:40px;top:830px;transform:rotate(-6deg);font-weight:800;font-size:30px;color:#fff;text-shadow:0 2px 10px rgba(6,34,47,.4)">*pop-up lesson<br>in progress</div>'+
 ticket('left:470px;right:50px;top:720px;transform:rotate(4deg)',inner,'#7fb7c9',90),foot='')
open(S+'/st/optB.html','w').write(B)
