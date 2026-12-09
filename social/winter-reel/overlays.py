import sys,re
S=sys.argv[1]
exec(open(S+'/st/head.py').read())
CSS="""body{margin:0;background:transparent}.c{position:relative;width:1080px;height:1920px;font-family:F;color:#fff}
.box{position:absolute;left:0;right:0;top:330px;text-align:center}
.k{font-weight:800;font-size:30px;letter-spacing:.18em;text-transform:uppercase;color:#FFC24A;text-shadow:0 2px 10px rgba(0,0,0,.45)}
.t{font-weight:900;font-size:104px;line-height:.98;letter-spacing:-.03em;text-shadow:0 3px 22px rgba(0,0,0,.45)}
.s{font-weight:700;font-size:40px;margin-top:22px;text-shadow:0 2px 12px rgba(0,0,0,.5)}"""
def page(inner,bg='transparent'):
    return '<!doctype html><html><head><meta charset=utf-8><style>'+font+CSS+'</style></head><body><div class="c" style="background:%s">%s</div></body></html>'%(bg,inner)
grad='<div style="position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(6,34,47,.55),rgba(6,34,47,0))"></div>'
K='<div class="k">&#10022; Winter in Cornwall &#10022;</div>'
O=[
 K+'<div class="t" style="margin-top:22px">Fresh, brisk<br>mornings</div>',
 '<div class="t">Seeking<br>shelter&hellip;</div>',
 '<div class="t">&hellip;searching<br>for %s</div>'%hl('waves'),
 '<div class="t">No crowds.</div><div class="s">Just us and the Atlantic.</div>',
 '<div class="t">Private lessons</div><div class="s">all winter long</div>',
 '<div class="t">10am &amp; 1pm</div><div class="s">November to March</div>',
 '<div class="t">Winter waves<br>are %s</div>'%hl('waiting'),
]
for i,o in enumerate(O): open(S+'/vid/o%d.html'%(i+1),'w').write(page(grad+'<div class="box">'+o+'</div>'))
gulls=re.sub(r'<svg class="doodle gulls"','<svg style="position:absolute;right:110px;top:300px;width:220px;height:auto;color:#fff"',D['gulls'],1)
van=re.sub(r'<svg class="doodle van[^"]*"','<svg style="position:absolute;left:50%;margin-left:-190px;top:1180px;width:380px;height:auto;color:#4AC3CE"',D['van'],1)
end=gulls+van+'<div style="position:absolute;left:0;right:0;top:470px;text-align:center">'+WM.replace('<svg class="ft-mark"','<svg style="display:block;margin:0 auto 60px;width:520px;height:auto"',1)+'<div class="t" style="font-size:96px;text-shadow:none">Private surf lessons</div><div class="t" style="font-size:96px;text-shadow:none;margin-top:14px">all %s</div><div class="s" style="text-shadow:none;margin-top:50px;color:#FFC24A">Book now &middot; link in bio</div></div>'%hl('year round')
open(S+'/vid/end.html','w').write(page(end,'#06222F'))
