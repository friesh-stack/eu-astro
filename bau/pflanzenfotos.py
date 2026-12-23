#!/usr/bin/env python3
"""Pflanzenfotos von Wikimedia Commons. 'wahl': je Pflanze 5 Kandidaten nach wahl/ ; 'fertig': die in pflanzen_wahl.json gewählten als garten/bild/<name>.webp samt Urhebern in fotos.json"""
import html,io,json,os,re,sys,time,urllib.parse,urllib.request
from PIL import Image,ImageOps
API="https://commons.wikimedia.org/w/api.php";UA="eu-astro-garten/1.0 (https://github.com/friesh-stack)"
OK=re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)",re.I)
P=dict(tomate="ripe tomatoes on vine plant",paprika="bell pepper fruit on plant",gurke="cucumber plant fruit growing",zucchini="zucchini plant fruit courgette",kuerbis="pumpkin field orange",bohne="green beans plant pods Phaseolus vulgaris",erbse="pea pods plant Pisum sativum",mais="sweet corn cob maize ear",aubergine="eggplant fruit on plant aubergine",melone="cantaloupe melon Cucumis melo fruit",erdbeere="strawberries ripe on plant",apfel="apples on tree ripe Malus domestica",himbeere="raspberries on bush Rubus idaeus",salat="lettuce heads garden Lactuca sativa",spinat="spinach leaves Spinacia oleracea",weisskohl="cabbage head field Brassica oleracea",gruenkohl="kale leaves garden curly",lauch="leek plants field Allium porrum",petersilie="parsley Petroselinum crispum leaves",basilikum="basil leaves Ocimum basilicum",mangold="Swiss chard rainbow stems",moehre="carrots bunch Daucus carota",radieschen="radishes bunch red",rotebete="beetroot beets Beta vulgaris",kartoffel="potatoes tubers harvest",zwiebel="onions Allium cepa bulbs",knoblauch="garlic bulbs Allium sativum",pastinake="parsnip roots Pastinaca sativa",brokkoli="broccoli head plant",blumenkohl="cauliflower head",sonnenblume="sunflower Helianthus annuus",ringelblume="Calendula officinalis flower",kapuziner="nasturtium Tropaeolum majus flower",rose="garden rose bloom",tulpe="tulips garden bloom",dahlie="Dahlia flower",lavendel="lavender flowers Lavandula angustifolia",okra="okra pods plant Abelmoschus esculentus",suesskartoffel="sweet potato tubers Ipomoea batatas",kresse="garden cress Lepidium sativum sprouts",feldsalat="Valerianella locusta corn salad")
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
        for zus in (' incategory:"Quality images"',""):
            try:
                for s in sorted(frage(generator="search",gsrnamespace=6,gsrsearch=b+" filetype:bitmap"+zus,gsrlimit=20),key=lambda s:s.get("index",99)):
                    i=info(s)
                    if i and i["titel"] not in [x["titel"] for x in L] and len(L)<(3 if zus else 6):L.append(i)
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
