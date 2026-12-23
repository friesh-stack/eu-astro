"""Baut je Sprache eine fertige Seite (Text steht im HTML) fuer usa-astro.com, india-astro.com, eu-astro.com/china und ergaenzt eu-astro.com.
Vorlagen: bau/vorlage-*.html, Texte: texte_seo.py. Braucht playwright und beautifulsoup4. Aufruf: python3 seo.py"""
import json,os,re,html,datetime,functools,threading,http.server,shutil
from bs4 import BeautifulSoup as BS
from playwright.sync_api import sync_playwright
from texte_seo import *
H='/home/claude/';HIER=os.path.dirname(os.path.abspath(__file__));HEUTE=datetime.date.today().isoformat()
S=dict(
 usa=dict(z=H+'usa-astro',u='https://usa-astro.com/',b='/',sp=['en','es','de','fr','it'],wurzel='en',t=USA,ids=['liste','oliste','ml','gl','zz','uUr'],n='USA-ASTRO',anker='</main>'),
 india=dict(z=H+'india-astro',u='https://india-astro.com/',b='/',sp=['hi','en','de','fr','es','it'],wurzel='en',t=INDIEN,ids=['zwoelf','neun','fl'],n='INDIA-ASTRO',anker='</main>'),
 china=dict(z=H+'eu-astro/china',u='https://eu-astro.com/china/',b='/china/',sp=['zh','en','de','fr','es','it'],wurzel='en',t=CHINA,ids=['zwoelf','fuenf','fl'],n='EU-ASTRO 黄历',anker='</main>'))
OG=dict(en='en_US',es='es_ES',de='de_DE',fr='fr_FR',it='it_IT',hi='hi_IN',zh='zh_CN')
esc=lambda s:html.escape(s,quote=True)
def fragen(q,l,kl='band'):
    return f'<section class="{kl}" id="fragen"><div class="in"><div class="kopf"><h2>{FT[l]}</h2></div><div class="fragen">'+''.join(f'<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a,b in q)+'</div></div></section>'
def kopf(titel,text,url,l,name,start,alt,bild,q,ico):
    g=[{"@type":"Organization","@id":start+"#anbieter","name":name,"url":start,"logo":ico+"icon-192.png"},
       {"@type":"WebSite","@id":start+"#website","url":start,"name":name,"publisher":{"@id":start+"#anbieter"}},
       {"@type":"WebPage","@id":url+"#seite","url":url,"name":titel,"description":text,"inLanguage":l,"isPartOf":{"@id":start+"#website"},"primaryImageOfPage":bild,"dateModified":HEUTE},
       {"@type":"FAQPage","@id":url+"#fragen","inLanguage":l,"mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}]
    return f'''<title>{esc(titel)}</title>
<meta name="description" content="{esc(text)}"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{url}">{alt}
<link rel="icon" href="{ico}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="{ico}icon-192.png"><link rel="apple-touch-icon" href="{ico}icon-180.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(name)}"><meta property="og:title" content="{esc(titel)}"><meta property="og:description" content="{esc(text)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{bild}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{OG[l]}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')}</script>'''
def bauen(k,br):
    c=S[k];roh=open(f'{HIER}/vorlage-{k}.html',encoding='utf-8').read();adr={l:c['u']+('' if l==c['wurzel'] else l+'/') for l in c['sp']}
    alt=''.join(f'<link rel="alternate" hreflang="{l}" href="{a}">' for l,a in adr.items())+f'<link rel="alternate" hreflang="x-default" href="{c["u"]}">'
    roh=re.sub(r'\s*<title>.*?</title>|\s*<meta name="description"[^>]*>|<link rel="canonical"[^>]*>','',roh,flags=re.S)
    roh=roh.replace('<meta charset="utf-8">',f'<meta charset="utf-8"><base href="{c["b"]}">',1)
    pf={l:a.split('.com',1)[1] for l,a in adr.items()}
    links='<p class="sprachlinks">'+' '.join(f'<a href="{pf[l]}" hreflang="{l}" lang="{l}">{LANG[l]}</a>' for l in c['sp'])+'</p>'
    k1=roh.index('</footer>');k1=roh.rindex('</div>',0,k1);roh=roh[:k1]+links+roh[k1:]
    roh=roh.replace('<script src="zaehler.js" defer>','<script src="zaehler.js" defer>').replace('</footer>','</footer>\n<script type="application/json" id="sprachadressen">'+json.dumps(pf)+'</script><script src="adresse.js?v=1"></script>',1)
    roh=roh.replace('</head>','<style>.fragen{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:26px 48px;margin-top:8px}.fragen h3{font-size:24px;line-height:1.25;margin:0 0 6px}.fragen p{margin:0;max-width:64ch}.sprachlinks{display:flex;flex-wrap:wrap;gap:4px 18px;margin:0}.sprachlinks a{display:inline-flex;align-items:center;min-height:32px}</style>\n</head>',1)
    shutil.copy(HIER+'/adresse.js',c['z']+'/adresse.js')
    raus={}
    for i,l in enumerate(c['sp']):
        ti,te,q=c['t'][l]
        s=re.sub(r'<html[^>]*>',f'<html lang="{l}"'+(f' data-l="{i}"' if l!=c['wurzel'] else '')+'>',roh,count=1)
        s=s.replace('<meta name="theme-color"',kopf(ti,te,adr[l],l,c['n'],c['u'],alt,c['u']+'bild/vorschau.jpg',q,c['u'])+'\n<meta name="theme-color"',1)
        s=s.replace('</main>',fragen(q,l)+'\n</main>',1);p=c['z']+('' if l==c['wurzel'] else '/'+l);os.makedirs(p,exist_ok=True);open(p+'/index.html','w',encoding='utf-8').write(s);raus[l]=p+'/index.html'
    # im Browser fertig rechnen, Text ins HTML schreiben
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),type('Q',(http.server.SimpleHTTPRequestHandler,),dict(__init__=lambda s,*a:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory=H+'eu-astro' if k=='china' else c['z']),log_message=lambda *a:0)));threading.Thread(target=srv.serve_forever,daemon=True).start()
    for i,l in enumerate(c['sp']):
        g=br.new_page(viewport=dict(width=1280,height=900),locale=OG[l].replace('_','-'));g.on('pageerror',lambda e:print('JS',k,l,e));g.goto(f'http://127.0.0.1:{srv.server_port}{pf[l]}');g.wait_for_timeout(900)
        d=g.evaluate('''ids=>({l:document.documentElement.lang,w:Object.fromEntries([...document.querySelectorAll("[data-w]")].map(e=>[e.dataset.w,e.textContent])),t:Object.fromEntries([...document.querySelectorAll("[data-t]")].map(e=>[e.dataset.t,e.textContent])),h:Object.fromEntries([...document.querySelectorAll("a[id],a[data-h]")].map(e=>[e.id||e.dataset.h,e.getAttribute("href")])),i:Object.fromEntries(ids.map(x=>[x,document.getElementById(x).innerHTML]))})''',c['ids']);g.close()
        assert d['l'].startswith(l),(k,l,d['l'])
        b=BS(open(raus[l],encoding='utf-8').read(),'html.parser')
        for e in b.select('[data-w]'):e.string=d['w'][e['data-w']]
        for e in b.select('[data-t]'):e.string=d['t'][e['data-t']]
        for e in b.select('a[id],a[data-h]'):
            x=e.get('id') or e['data-h']
            if x in d['h']:e['href']=d['h'][x]
        for x,inn in d['i'].items():
            e=b.find(id=x);e.clear();e.append(BS(inn,'html.parser'))
        open(raus[l],'w',encoding='utf-8').write(b.decode(formatter='minimal'));print(k,l,len(' '.join(b.body.get_text(' ').split()).split()),'Woerter',os.path.getsize(raus[l])//1024,'KB')
    srv.shutdown();return adr
def karte(gr):
    o='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for adr,x in gr:
        al=''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{a}"/>' for l,a in adr.items())+f'<xhtml:link rel="alternate" hreflang="x-default" href="{x}"/>'
        for a in adr.values():o+=f'<url><loc>{a}</loc><lastmod>{HEUTE}</lastmod>{al}</url>\n'
    return o+'</urlset>\n'
def europa():
    U='https://eu-astro.com/';adr=dict(de=U,en=U+'en/',fr=U+'fr/');alt=''.join(f'<link rel="alternate" hreflang="{l}" href="{a}">' for l,a in adr.items())+f'<link rel="alternate" hreflang="x-default" href="{U}">'
    for l,a in adr.items():
        f=H+'eu-astro/'+('' if l=='de' else l+'/')+'index.html';t=open(f,encoding='utf-8').read();ti,te,q=EU[l]
        t=re.sub(r'<!--seo-->.*?<!--/seo-->\n?','',t,flags=re.S);k=t.index('</head>');h,r=t[:k],t[k:]
        h=re.sub(r'<link rel="(?:alternate|canonical)"[^>]*>\n?|<title>.*?</title>\n?|<meta name="(?:claude:search|description|robots)"[^>]*>\n?','',h,flags=re.S)
        h=h.replace('<meta name="theme-color"','<!--seo-->'+kopf(ti,te,a,l,'EU-ASTRO',U,alt,U+'img/vorschau.jpg',q,U)+'<!--/seo-->\n<meta name="theme-color"',1)
        fr='<!--seo--><section class="wrap section" id="fragen"><div class="section-title"><div><h2>'+FT[l]+'</h2></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:24px 48px">'+''.join(f'<div><h3 style="margin:0 0 6px">{esc(x)}</h3><p style="margin:0">{esc(y)}</p></div>' for x,y in q)+'</div></section><!--/seo-->\n'
        n='<section class="wrap section legal" id="impressum">';assert r.count(n)==1;r=r.replace(n,fr+n)
        open(f,'w',encoding='utf-8').write(h+r)
    return adr
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch(args=['--enable-unsafe-swiftshader']);A={k:bauen(k,br) for k in S}
    e=europa();W=lambda f,t:open(f,'w',encoding='utf-8').write(t)
    W(H+'usa-astro/sitemap.xml',karte([(A['usa'],S['usa']['u'])]));W(H+'india-astro/sitemap.xml',karte([(A['india'],S['india']['u'])]));W(H+'eu-astro/sitemap.xml',karte([(e,'https://eu-astro.com/'),(A['china'],S['china']['u'])]))
