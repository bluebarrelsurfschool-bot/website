exec(open(S+'/st/body.py').read().split('P=[]')[0])
PH='/home/user/website/social/photo-fistral-coach-laughing.jpg'
SMALL='font-weight:800;font-size:34px;letter-spacing:.01em'
# 1: zoomed full-bleed, type bottom-left over navy fade, nothing in the sky
z='<div style="position:absolute;inset:0;background:url(file://%s) -300px -500px/1734px 2600px no-repeat"></div>'%PH
fade='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,34,47,.45) 0%,rgba(6,34,47,0) 38%)"></div>'
A=page(NV,'#fff',z+fade+
 '<div style="position:absolute;left:70px;right:70px;top:260px">'+KICK%SU+'<div class="big" style="font-size:170px;margin-top:22px;text-shadow:0 4px 24px rgba(6,34,47,.25)">Give them<br>a %s</div><div style="margin-top:30px"><span style="display:inline-block;background:#06222F;color:#fff;border-radius:99px;padding:14px 30px;box-shadow:0 8px 20px rgba(0,0,0,.25);%s">Vouchers from &pound;100 &middot; link in bio</span></div></div>'%(hl('story.'),SMALL),foot='')
open(S+'/st/minA.html','w').write(A)
# 2: orange block on top with hand-drawn wave edge, photo below
ph='<div style="position:absolute;inset:0;background:url(file://%s) -120px 0/1281px 1920px no-repeat"></div>'%PH
edge='<svg style="position:absolute;left:0;top:700px;width:1080px;height:90px" viewBox="0 0 1080 90" preserveAspectRatio="none"><path d="M0 0H1080V40C1000 75 930 80 850 52C770 24 700 22 620 50C540 78 470 82 390 54C310 26 240 22 160 50C100 70 50 70 0 56Z" fill="#F15A29"/></svg>'
B=page(OR,'#fff',ph+'<div style="position:absolute;left:0;right:0;top:0;height:702px;background:#F15A29"></div>'+edge+
 stars([(900,300,28,.9),(980,450,16,.7),(110,330,18,.7)])+
 '<div style="position:absolute;left:0;right:0;top:270px;text-align:center">'+KICK%NV+'<div class="big" style="font-size:170px;margin-top:20px">Christmas,<br><span style="color:#06222F">sorted.</span></div></div>'+
 '<div style="position:absolute;left:0;right:0;top:672px;text-align:center"><span style="display:inline-block;box-shadow:0 8px 20px rgba(0,0,0,.25);background:#06222F;color:#fff;border-radius:99px;padding:16px 34px;%s">Surf lesson vouchers from &pound;100 &middot; link in bio</span></div>'%SMALL,foot='')
open(S+'/st/minB.html','w').write(B)
