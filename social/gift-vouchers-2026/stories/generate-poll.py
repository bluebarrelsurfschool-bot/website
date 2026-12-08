exec(open(S+'/st/body.py').read().split('P=[]')[0])
PH='/home/user/website/social/photo-gwithian-summer-lesson.jpg'
h=page(NV,'#fff',
 '<div style="position:absolute;inset:0;background:url(file://%s) -880px 300px/2878px 1920px no-repeat"></div>'%PH+
 '<div style="position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(180deg,rgba(6,34,47,0),rgba(6,34,47,.75))"></div>'+
 '<div style="position:absolute;left:0;right:0;top:0;height:800px;background:#C9CFD2"></div>'+
 '<div style="position:absolute;left:0;right:0;top:250px;text-align:center;color:#6B7A80"><div class="kick" style="color:#7d8b90">Christmas gift dilemma</div><div class="big" style="font-size:110px;margin-top:40px;color:#7d8b90">Another pair<br>of socks?</div></div>'+
 '<div style="position:absolute;left:50%;top:740px;margin-left:-60px;width:120px;height:120px;border-radius:50%;background:#FFC24A;color:#06222F;display:grid;place-items:center;font-weight:900;font-size:46px;box-shadow:0 8px 20px rgba(0,0,0,.2)">or</div>'+
 stars([(880,960,28,.95),(140,1020,18,.85),(980,1140,16,.8)])+
 '<div style="position:absolute;left:0;right:0;top:1530px;text-align:center"><div class="big" style="font-size:112px;text-shadow:0 2px 18px rgba(0,0,0,.3)">their first %s</div><div style="margin-top:26px;font-weight:800;font-size:32px;letter-spacing:.04em">Surf lesson gift vouchers from &pound;100 &middot; link in bio</div></div>'%hl('wave?'),
 foot='')
open(S+'/st/poll.html','w').write(h)
