#!/usr/bin/env python3
"""Pflanzenfotos von Wikimedia Commons. 'wahl': je Pflanze 5 Kandidaten nach wahl/ ; 'fertig': die in pflanzen_wahl.json gewählten als garten/bild/<name>.webp samt Urhebern in fotos.json"""
import html,io,json,os,re,sys,time,urllib.parse,urllib.request
from PIL import Image,ImageOps
API="https://commons.wikimedia.org/w/api.php";UA="eu-astro-garten/1.0 (https://github.com/friesh-stack)"
OK=re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)",re.I)
P=dict(tomate="tomatoes plant",paprika="bell pepper plant",gurke="cucumber plant",zucchini="zucchini plant",kuerbis="pumpkins",bohne="green beans",erbse="pea pods",mais="corn cob",aubergine="eggplant fruit",melone="cantaloupe",erdbeere="strawberries",apfel="apples tree",himbeere="raspberries",salat="lettuce garden",spinat="Spinacia oleracea",weisskohl="white cabbage field",gruenkohl="curly kale",lauch="leek field",petersilie="Petroselinum crispum",basilikum="Ocimum basilicum",mangold="Swiss chard",moehre="carrots bunch",radieschen="radishes",rotebete="beetroot",kartoffel="potatoes harvest",zwiebel="onions",knoblauch="garlic bulbs",pastinake="parsnips",brokkoli="broccoli",blumenkohl="cauliflower",sonnenblume="Helianthus annuus",ringelblume="Calendula officinalis",kapuziner="Tropaeolum majus",rose="rose garden flower",tulpe="tulips red",dahlie="Dahlia flower",lavendel="lavender field",okra="okra pods",suesskartoffel="sweet potatoes",kresse="Lepidium sativum",feldsalat="Valerianella locusta")
W=dict(tomate="Tomato",paprika="Bell pepper",gurke="Cucumber",zucchini="Zucchini",kuerbis="Pumpkin",bohne="Green bean",erbse="Pea",mais="Maize",aubergine="Eggplant",melone="Cantaloupe",erdbeere="Strawberry",apfel="Apple",himbeere="Raspberry",salat="Lettuce",spinat="Spinach",weisskohl="Cabbage",gruenkohl="Kale",lauch="Leek",petersilie="Parsley",basilikum="Basil",mangold="Chard",moehre="Carrot",radieschen="Radish",rotebete="Beetroot",kartoffel="Potato",zwiebel="Onion",knoblauch="Garlic",pastinake="Parsnip",brokkoli="Broccoli",blumenkohl="Cauliflower",okra="Okra",suesskartoffel="Sweet potato",kresse="Garden cress",feldsalat="Valerianella locusta",ringelblume="Calendula officinalis",kapuziner="Tropaeolum majus",dahlie="Dahlia",sonnenblume="Helianthus annuus")
def leit(t):
    n=[]
    for sp in ("en","de"):
        try:
            p=json.loads(hole(f"https://{sp}.wikipedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",prop="pageimages",piprop="name",redirects=1,titles=t))))["query"]["pages"]
            n+=["File:"+x["pageimage"] for x in p.values() if "pageimage" in x]
        except Exception as e:print(t,e)
    return n
def hole(u):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=60) as r:return r.read()
        except Exception as e:
            print("!",e);time.sleep(5*(i+1))
def frage(**q):return json.loads(hole(API+"?"+urllib.parse.urlencode(dict(action="query",format="json",prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=1000,**q))))["query"]["pages"].values()
def info(s):
    ii=(s.get("imageinfo") or [{}])[0];m=ii.get("extmetadata",{});l=m.get("LicenseShortName",{}).get("value","")
    if not OK.match(l) or ii.get("width",0)<1000 or ii["width"]<ii["height"]*.95:return
    return dict(titel=s["title"],url=ii.get("thumburl") or ii["url"],seite=ii["descriptionurl"],autor=re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",html.unescape(m.get("Artist",{}).get("value","")))).strip()[:70] or "unbekannt",lizenz=l,lizenz_url=m.get("LicenseUrl",{}).get("value",""))
def bild(u):return ImageOps.exif_transpose(Image.open(io.BytesIO(hole(u)))).convert("RGB")
if sys.argv[1]=="wahl":
    os.makedirs("wahl",exist_ok=True);A={}
    for k,b in P.items():
        L=[]
        for n in dict.fromkeys(leit(W[k]) if k in W else []):
            for s in frage(titles=n):
                i=info(s)
                if i:L.append(i)
        for zus in (' incategory:"Quality images"',""):
            try:
                for s in sorted(frage(generator="search",gsrnamespace=6,gsrsearch=b+" filetype:bitmap"+zus,gsrlimit=20),key=lambda s:s.get("index",99)):
                    i=info(s)
                    if i and i["titel"] not in [x["titel"] for x in L] and len(L)<(5 if zus else 6):L.append(i)
            except Exception as e:print(k,e)
            time.sleep(.4)
        A[k]=L;Z=Image.new("RGB",(6*200,150))
        for n,i in enumerate(L):
            try:Z.paste(ImageOps.fit(bild(i["url"]),(198,150)),(n*200,0))
            except Exception as e:print(k,n,e)
            time.sleep(.3)
        Z.save(f"wahl/{k}.jpg",quality=80);print(k,len(L))
    json.dump(A,open("wahl/wahl.json","w"),ensure_ascii=False,indent=1)
else:
    W=json.load(open("bau/pflanzen_wahl.json"));os.makedirs("garten/bild",exist_ok=True);F={}
    for k,i in W.items():
        ImageOps.fit(bild(i["url"]),(720,540)).save(f"garten/bild/{k}.webp",quality=80);F[k]={x:i[x] for x in ("titel","seite","autor","lizenz","lizenz_url")};print(k);time.sleep(.3)
    json.dump(F,open("garten/fotos.json","w"),ensure_ascii=False,separators=(",",":"))
