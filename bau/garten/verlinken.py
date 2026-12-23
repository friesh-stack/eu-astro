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
open(p,'w',encoding='utf-8').write(t)
def sm(f,urls):
    t=open(f,encoding='utf-8').read();t=re.sub(r'<url><loc>[^<]*/gart?d?en/.*?</url>\n?','',t,flags=re.S)
    open(f,'w',encoding='utf-8').write(t.replace('</urlset>',''.join(f'<url><loc>{u}</loc>{x}</url>\n' for u,x in urls)+'</urlset>'))
sm(H+'eu-astro/sitemap.xml',[('https://eu-astro.com/garten/','')])
U='https://usa-astro.com/garden/';al=''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h,u in(('en',U),('es',U+'es/'),('de',U+'de/'),('x-default',U)))
sm(H+'usa-astro/sitemap.xml',[(u,al) for u in(U,U+'es/',U+'de/')])
