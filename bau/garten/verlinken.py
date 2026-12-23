"""Setzt die Hinweise auf den Pflanzkalender in eu-astro.com (nach build10.py/seo.py erneut aufrufen) und ergänzt die Sitemaps."""
import re
H='/home/claude/'
p=H+'eu-astro/index.html';t=open(p,encoding='utf-8').read()
t=re.sub(r'<!--garten-->.*?<!--/garten-->','',t,flags=re.S)
a='<a href="#kalender">Kalender</a>';assert a in t;t=t.replace(a,'<!--garten--><a class="nav-in" href="garten/">Garten</a><!--/garten-->'+a,1)
i=t.index('id="kalender"');j=t.index('<p class="model-note">',i)
b=''.join(f'<img src="garten/bild/{k}.webp?v=1" alt="" width="720" height="540" loading="lazy">' for k in('tomate','moehre','salat','sonnenblume'))
t=t[:j]+'<!--garten--><style>.gartenlink{display:grid;grid-template-columns:1fr 1.1fr;gap:26px;align-items:center;margin:28px 0;padding:22px 26px;border-radius:18px;border:1px solid #5fcf7f66;background:linear-gradient(120deg,#12382b,#111b33);color:#f3f0e4;box-shadow:0 0 50px #5fcf7f26}.gartenlink h3{font:500 28px/1.2 var(--serif);color:#ffe6b8}.gartenlink p{margin:8px 0 16px;color:#dbe4dd}.gartenlink .gb{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.gartenlink img{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:12px}@media(max-width:760px){.gartenlink{grid-template-columns:1fr}}</style><div class="gartenlink"><div><h3>Säen und pflanzen nach dem Mond</h3><p>Dein Tages- und Wochenplan für den Garten: Wurzeltag, Blatttag, Blütentag oder Fruchttag, mit rund 40 Pflanzen im Bild.</p><a class="btn primary" href="garten/">Zum Pflanzkalender</a></div><div class="gb">'+b+'</div></div><!--/garten-->'+t[j:]
k='<a href="https://usa-astro.com/">Astrologie in den USA</a>'
t=t.replace(k,k+'<!--garten--><a href="garten/">Pflanzkalender nach dem Mond</a><!--/garten-->',1)
# Jahreshoroskop und Mondkalender (jahr27)
t=re.sub(r'<!--jahr-->.*?<!--/jahr-->','',t,flags=re.S)
from sys import path;path.insert(0,H+'eu-astro/bau/jahr');from texte import ZN,SL
k='<section id="tageshoroskop"';assert k in t
t=t.replace(k,'<!--jahr--><style>.j27{background:radial-gradient(ellipse at 20% 0,#3b2560,#0f1830 60%);color:#f6efe0;padding:44px 0}.j27 h2{font-size:clamp(2rem,4vw,2.85rem);color:#ffe6b8}.j27 p{margin:8px 0 22px;color:#dcdff0;max-width:62ch}.j27 .jz{display:grid;grid-template-columns:repeat(12,1fr);gap:10px}.j27 .jz a{text-align:center;font-size:.86rem;line-height:1.3}.j27 img{width:100%;height:auto;border-radius:50%;box-shadow:0 0 0 1px #e8c48188,0 0 22px #ffca6a33;display:block;margin-bottom:6px;transition:transform .2s}.j27 a:hover img{transform:scale(1.07)}.j27 .jb{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}@media(max-width:900px){.j27 .jz{grid-template-columns:repeat(4,1fr)}}</style><section class="j27" id="jahr2027"><div class="wrap"><h2>Dein Jahr 2027</h2><p>Das Jahreshoroskop für alle zwölf Sternzeichen: Liebe, Beruf und die Tage, auf die es ankommt.</p><div class="jz">'+''.join(f'<a href="jahreshoroskop-2027/{b}/"><img src="jahreshoroskop-2027/bild/{b}.webp?v=1" alt="" width="640" height="640" loading="lazy">{a}</a>' for a,b in zip(ZN,SL))+'</div><div class="jb"><a class="btn primary" href="jahreshoroskop-2027/">Jahreshoroskop 2027 lesen</a><a class="btn ghost" href="mondkalender-2027/">Mondkalender 2027</a></div></div></section><!--/jahr-->'+k,1)
k='<!--garten--><a class="nav-in" href="garten/">';t=t.replace(k,'<!--jahr--><a class="nav-in" href="jahreshoroskop-2027/">2027</a><!--/jahr-->'+k,1)
open(p,'w',encoding='utf-8').write(t)
def sm(f,urls):
    t=open(f,encoding='utf-8').read();t=re.sub(r'<url><loc>[^<]*/(?:garten|garden|jahreshoroskop-2027|mondkalender-2027)/.*?</url>\n?','',t,flags=re.S)
    open(f,'w',encoding='utf-8').write(t.replace('</urlset>',''.join(f'<url><loc>{u}</loc>{x}</url>\n' for u,x in urls)+'</urlset>'))
E='https://eu-astro.com/';sm(H+'eu-astro/sitemap.xml',[(E+'garten/',''),(E+'jahreshoroskop-2027/',''),(E+'mondkalender-2027/','')]+[(E+'jahreshoroskop-2027/'+x+'/','') for x in SL])
U='https://usa-astro.com/garden/';al=''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h,u in(('en',U),('es',U+'es/'),('de',U+'de/'),('x-default',U)))
sm(H+'usa-astro/sitemap.xml',[(u,al) for u in(U,U+'es/',U+'de/')])
