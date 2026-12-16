import json,re,io,base64,qrcode
src=open('logboek_5.html').read()
HEAD=src[:src.index('<body>')]
EXTRA='''<style>
.g50{display:grid;grid-template-columns:repeat(8,1fr);gap:1.2mm;margin:1mm 0 3mm}
.g50 figure{margin:0;position:relative}.g50 img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}
.g50 span{position:absolute;left:0;top:0;background:#fff;color:#222;font-size:2.4mm;font-weight:700;padding:.3mm 1mm}
.g50 figure.t span{background:#6b1b7b;color:#fff}
.t10{display:grid;grid-template-columns:62mm 1fr;gap:5mm;margin:0 0 4.6mm;break-inside:avoid}
.t10 img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}
.t10 h2{margin:0 0 1.4mm!important}
.t10 p{margin:0 0 1.2mm!important;font-size:3.4mm!important;line-height:1.4!important}
.fm{display:block;width:100%;max-height:235mm;object-fit:contain;margin:0 auto}
.ph3{display:grid;grid-template-columns:1fr 1fr 28mm;gap:4mm;align-items:end;margin-top:4mm}
.ph3 figure{margin:0}.ph3 img{width:100%;display:block}.ph3 figcaption{font-size:3mm;color:#555;margin-top:1mm}
.qa p{margin:0 0 3.4mm}
.qa b{display:block;margin-bottom:.6mm}
.src{font-size:3mm!important;color:#666!important}
@media(max-width:560px){.g50{grid-template-columns:repeat(4,1fr)}.t10,.ph3{grid-template-columns:1fr}}
</style>'''
def page(fn,title,h1,body,code='LV4.3'):
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',HEAD).replace('<link rel="stylesheet" href="blok5.css">','<link rel="stylesheet" href="blok5.css">'+EXTRA)
    sheets=''.join(f'<div class="sheet"><div class="hd"><h1>{t}</h1><div class="r"><u>{code}</u><span>BLOK 6</span></div></div><div class="in tx">'+('<button class="pr" onclick="window.print()">Print of sla op als PDF</button>' if k==0 else '')+f'{b}</div></div>' for k,(t,b) in enumerate(zip(h1 if isinstance(h1,list) else [h1], body if isinstance(body,list) else [body])))
    open(fn,'w').write(h+'<body>'+sheets+'</body></html>')
def qr(url):
    b=io.BytesIO(); qrcode.make(url,box_size=6,border=1).save(b,format='PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def e(s): return s.replace('&','&amp;').replace('<','&lt;')
d=json.load(open('/tmp/sgcdata.json')); D=d['D']; T10=d['T10']; TOP={int(k):v for k,v in d['TOP'].items()}
FAM={"films":"Film","series":"Serie","anim":"Animatie","toy":"Speelgoed","games":"Game","extra":"Film en serie","comics":"Comic","park":"Beleving","game2":"Game"}

# week 1 antwoorden
page('sgc_wk1.html','SMART GEN CLUB WEEK 1','SMART GEN CLUB<br>WEEK 1','''<h3>Audiovisueel onderzoek</h3>
<p>Coen Geldof. Smart Gen Club blok 6, week 1, met docent Joao Loupatty.</p>
<p><b>De opdracht</b><br>Verzamel 50 beelden als inspiratie voor het mediaconcept dat jullie ontwikkelen. Zoek bij de top 10 afbeeldingen wie het gemaakt heeft, in welk genre dit valt, welke keywords hierbij passen en wat jij hier interessant aan vindt. Wij deden dit voor Star Wars, de beelden staan op de volgende pagina's.</p>
<div class="qa">
<p><b>Wat heeft audiovisueel onderzoek te maken met ethiek? Wat is de ethische kant van onderzoek doen?</b>Vooral niet kopiëren of AI slop maken. Je wilt geen werk stelen en omtoveren tot AI slop. Vooral omdat achter jouw inspiratie een persoon achter het beeld zit.</p>
<p><b>Hoe kan het gebeuren dat een AI model het werk van een illustrator bijna 1 op 1 kopieert?</b>Vooral door niet genoeg te prompten of te “remixen”, zodat het wel een echte eigen graphic wordt.</p>
<p><b>Hoe kun je dat voorkomen?</b>Bijhouden waar je inspiratie vandaan komt, zodat je goed kan zien wat je gebruikt.</p>
<p><b>Hoe speelt visual research hier een rol in?</b>Je moet goed de vakjargon kennen. En als jij goed kan beschrijven wat je mooi vindt, kan de AI veel beter jouw idee meenemen. Als jouw onderzoek goed met jargon beschreven is, wordt jouw product ook veel meer uniek.</p>
</div>''')
page('sgc_wk1_formulier.html','SMART GEN CLUB WEEK 1 FORMULIER','SMART GEN CLUB<br>WEEK 1','<img class="fm" src="sgc_wk1_formulier.jpg" alt="Smart Gen Club week 1, ingevuld formulier">')
figs=''.join(f'<figure class="{"t" if n in TOP else ""}"><img src="sgc/beelden/{n:02d}.jpg" alt="{e(t)}"><span>{n}</span></figure>' for n,f,t,*_ in D)
lst=''.join(f'{n}. {e(t)}; ' for n,f,t,*_ in D).rstrip('; ')
page('sgc_wk1_beelden.html','SMART GEN CLUB WEEK 1 50 BEELDEN','SMART GEN CLUB<br>WEEK 1, 50 BEELDEN',f'''<h3>Onze 50 beelden</h3>
<p>Films, series, animatie, games, speelgoed, comics en de parken. De paarse nummers zijn onze top 10.</p>
<div class="g50">{figs}</div>
<p class="src">{lst}.</p>
<p class="src">Beelden via Wookieepedia, opgehaald op 10 november 2026. Alleen voor de schoolopdracht, niet voor publicatie. Rechten liggen bij Lucasfilm, Disney en de studio's.</p>''')
D_by={x[0]:x for x in D}
def blk(t):
    n,maker,genre,kw,why=t; tl=D_by[n][2]
    return f'<div class="t10"><img src="sgc/beelden/{n:02d}.jpg" alt="{e(tl)}"><div><h2>{TOP[n]}. {e(tl)}</h2><p><b>Maker:</b> {e(maker)}</p><p><b>Genre:</b> {e(genre)}</p><p><b>Keywords:</b> {e(", ".join(kw))}</p><p><b>Wat ik interessant vind:</b> {e(why)}</p></div></div>'
page('sgc_wk1_top10.html','SMART GEN CLUB WEEK 1 TOP 10','SMART GEN CLUB<br>WEEK 1, TOP 10','<h3>Top 1 tot 5</h3>'+''.join(blk(t) for t in T10[:5]))
page('sgc_wk1_top10b.html','SMART GEN CLUB WEEK 1 TOP 10 VERVOLG','SMART GEN CLUB<br>WEEK 1, TOP 10','<h3>Top 6 tot 10</h3>'+''.join(blk(t) for t in T10[5:]))
q=qr('https://geldof71.github.io/starwars-xperience-proces/sgc/DANNY_mediapark.mp4')
page('sgc_mediapark.html','SMART GEN CLUB EXCURSIE MEDIAPARK','SMART GEN CLUB<br>EXCURSIE MEDIAPARK',f'''<h3>Smart Gen Club special: Mediapark Hilversum</h3>
<p>Een extra Smart Gen Club zonder formulier: een excursie naar het Mediapark, met een workshop van Andrew Buckley. Het was ook een voorbereiding op het 48 uur filmproject.</p>
<div class="qa">
<p><b>Wat was de opdracht?</b>Maak in de workshop een AI filmpje.</p>
<p><b>Wat hebben we gemaakt?</b>DANNY, een horror shortfilm over Danny, een docent van ons. We hebben hem omgezet tot een AI film. Alles in de film is met AI gemaakt.</p>
<p><b>Welke tools gebruikten we?</b>Claude en Higgsfield.</p>
<p><b>Wie deed wat?</b>We hebben het idee met z&#39;n vijven bedacht. Ik heb eigenlijk alles geëdit.</p>
<p><b>Is het gelukt?</b>Niet helemaal. We hebben de film niet afgekregen, omdat we niet genoeg credits hadden.</p>
<p><b>Wat neem ik mee?</b>Ik vond het vooral heel gaaf om te zien dat Danny zo goed was nagemaakt met AI. Dat wil ik graag meenemen.</p>
</div>
<div class="ph3"><figure><img src="sgc/danny_atrium.jpg" alt="Danny, nagemaakt met AI"><figcaption>Danny, nagemaakt met AI.</figcaption></figure><figure><img src="sgc/danny_backrooms.jpg" alt="Danny in de gele horror ruimte"><figcaption>Danny in de gele horror ruimte.</figcaption></figure><figure><img src="{q}" alt="QR naar de film"><figcaption>Scan voor de film.</figcaption></figure></div>''')
# cover
h=re.sub(r'<title>.*?</title>','<title>LV4.3 SMART GEN CLUBS</title>',HEAD)
open('sgc_cover.html','w').write(h+'<style>.cv{width:210mm;height:297mm;background:#6b1b7b;color:#fff;font-family:Muli,Mulish,Arial,sans-serif;position:relative;margin:0 auto}.cv h1{position:absolute;left:16mm;top:118mm;margin:0;font-size:22mm;font-weight:800;line-height:1}.cv p{position:absolute;left:16mm;top:144mm;margin:0;font-size:8mm;font-weight:800}.cv small{position:absolute;left:16mm;bottom:16mm;font-size:3.6mm}</style><body><div class="cv"><h1>LV4.3</h1><p>Smart Gen Clubs</p><small>Blok 6. Coen Geldof</small></div></body></html>')
