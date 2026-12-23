"""Vorschaubilder 1200x630 und Symbole"""
import io,http.server,threading
from PIL import Image
from playwright.sync_api import sync_playwright
H='/home/claude/'
ST='M50 8Q55 45 92 50Q55 55 50 92Q45 55 8 50Q45 45 50 8Z';US='M50 10l11.8 27.2 29.5 2.7-22.3 19.5 6.6 28.9L50 73.1 24.4 88.3 31 59.4 8.7 39.9l29.5-2.7z'
I=dict(eu=('#16224a','#0a1026',f'<path d="{ST}" fill="#f0c27a"/>'),usa=('#14305c','#050914',f'<path d="{US}" fill="#ff7a4a"/>'),india=('#5a1240','#1a0620','<circle cx="50" cy="50" r="33" fill="#e2572b"/><circle cx="50" cy="50" r="40" fill="none" stroke="#f3c262" stroke-width="4"/><circle cx="39" cy="42" r="7" fill="#b93a1b"/><circle cx="60" cy="59" r="10" fill="#c24320"/><circle cx="60" cy="36" r="4" fill="#b93a1b"/>'),china=('#b3221a','#5c0b0b','<circle cx="50" cy="50" r="32" fill="#f6d27c"/><rect x="38" y="38" width="24" height="24" fill="#8e1613"/><circle cx="50" cy="50" r="38" fill="none" stroke="#f6d27c" stroke-width="3"/>'))
Z=dict(eu=(H+'eu-astro/','img/','/en/'),usa=(H+'usa-astro/','bild/','/'),india=(H+'india-astro/','bild/','/'),china=(H+'eu-astro/china/','bild/','/china/'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-unsafe-swiftshader'])
    for k,(z,o,u) in Z.items():
        a,c,s=I[k];g=b.new_page(viewport=dict(width=512,height=512));g.set_content(f'<body style="margin:0"><svg viewBox="0 0 100 100" width="512" height="512"><defs><radialGradient id="g"><stop stop-color="{a}"/><stop offset="1" stop-color="{c}"/></radialGradient></defs><rect width="100" height="100" rx="20" fill="url(#g)"/>{s}</svg>');im=Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA');g.close()
        for n in(180,192):im.resize((n,n),Image.LANCZOS).save(f'{z}icon-{n}.png')
        im.save(z+'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
        srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),type('Q',(http.server.SimpleHTTPRequestHandler,),dict(__init__=lambda s,*x,d=H+('eu-astro' if k in('eu','china') else k+'-astro'):http.server.SimpleHTTPRequestHandler.__init__(s,*x,directory=d),log_message=lambda *x:0)));threading.Thread(target=srv.serve_forever,daemon=True).start()
        g=b.new_page(viewport=dict(width=1200,height=630),locale='en-US');g.goto(f'http://127.0.0.1:{srv.server_port}{u}');g.add_style_tag(content='header,.halt,.motion-control,.topbar{display:none!important}.hero{min-height:630px!important}.unten{display:none!important}');g.wait_for_timeout(3500)
        Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(z+o+'vorschau.jpg',quality=84);g.close();srv.shutdown()
