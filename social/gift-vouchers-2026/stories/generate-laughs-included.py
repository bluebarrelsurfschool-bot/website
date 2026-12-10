exec(open(S+'/st/body.py').read().split('P=[]')[0])
PH='/home/user/website/social/photo-fistral-coach-laughing.jpg'
# blurred sky copy behind, sharp photo width 1080 anchored bottom, top edge faded
bg='<div style="position:absolute;inset:-60px;background:url(file://%s) center top/1300px auto no-repeat;filter:blur(30px)"></div>'%PH
main='<div style="position:absolute;left:0;right:0;bottom:0;height:1619px;background:url(file://%s) 0 0/1080px 1619px no-repeat;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 260px)"></div>'%PH
TAG="""<div style="position:absolute;left:110px;top:640px;width:560px;transform:rotate(-5deg);transform-origin:50% -120px">
<svg style="position:absolute;left:240px;top:-150px;width:80px;height:180px;overflow:visible" viewBox="0 0 80 180"><path d="M40 0 C20 50 60 90 40 160" fill="none" stroke="#F15A29" stroke-width="6" stroke-linecap="round"/></svg>
<div style="position:relative;background:#EDF6F8;color:#06222F;padding:46px 40px 30px;clip-path:polygon(70px 0,calc(100% - 70px) 0,100% 70px,100% 100%,0 100%,0 70px);box-shadow:0 18px 40px rgba(6,34,47,.3)">
<div style="position:absolute;left:50%;top:22px;margin-left:-14px;width:28px;height:28px;border-radius:50%;background:#4AC3CE;box-shadow:inset 0 0 0 7px #EDF6F8, 0 0 0 4px #F15A29"></div>
<div style="text-align:center;margin-top:24px"><span class="tag" style="display:inline-block;border:2px solid #4AC3CE;background:rgba(74,195,206,.18);border-radius:99px;padding:5px 16px;font-weight:600;font-size:20px;letter-spacing:.08em;text-transform:uppercase">Gift voucher</span>
<div style="font-weight:800;font-size:38px;margin-top:14px;line-height:1.1">2-hour private<br>surf lesson</div>
<div style="font-weight:900;font-size:96px;line-height:1;margin-top:8px;color:#028BBC;letter-spacing:-.03em"><span style="font-size:30px;font-weight:600;color:#44616C;margin-right:8px;letter-spacing:0">from</span>&pound;100</div>
<div style="margin-top:18px;padding-top:16px;border-top:3px dashed #B3D5DD;font-weight:600;font-size:23px;color:#44616C">All kit included &middot; valid 12 months</div></div></div></div>"""
BUB="""<div style="position:absolute;left:770px;top:860px;width:230px;height:150px;transform:rotate(8deg)">
<svg style="position:absolute;inset:0;overflow:visible" viewBox="0 0 230 150"><path d="M30 18 C90 4 170 6 210 26 C232 50 226 92 196 106 C160 120 120 118 96 116 L52 148 L64 112 C24 106 4 84 8 56 C10 36 18 24 30 18Z" fill="#fff" stroke="#06222F" stroke-width="6" stroke-linejoin="round"/></svg>
<div style="position:relative;text-align:center;padding-top:34px;font-weight:900;font-size:50px;color:#F15A29;letter-spacing:-.02em">haha!</div></div>"""
h=page(NV,'#fff',bg+main+stars([(900,300,30,.95),(990,470,20,.85),(80,560,18,.8),(160,300,14,.7)])+
 '<div style="position:absolute;left:0;right:0;top:250px;text-align:center">'+KICK%'#fff'+'<div class="big" style="font-size:150px;margin-top:22px;text-shadow:0 4px 24px rgba(6,34,47,.25)">Laughs<br>%s</div></div>'%hl('included')+
 doo('gulls','right:90px;top:640px;width:200px','#fff')+TAG+BUB+
 '<div style="position:absolute;left:46px;top:1236px;transform:rotate(-4deg)"><span style="display:inline-block;background:#F15A29;color:#fff;border-radius:99px;padding:12px 26px;font-weight:800;font-size:30px;box-shadow:0 8px 20px rgba(0,0,0,.25)">Link in bio &rarr;</span></div>',foot='')
open(S+'/st/laughs.html','w').write(h)
