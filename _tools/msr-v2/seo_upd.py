import json,re
P=json.load(open('posts.json'))
M="https://static.metricool.com/planner/202612/6402203-file-%s.jpeg"
posts=[
("p04-scriptlive","450321609","9202328335750678641","Tips jualan online",["12453376149427300222","14096763330381596240","17277049130688744540","5460116350139788623","16825526958309826075","14373042271943032473","9339568451954812662"]),
("p05-hargaadmin","450321630","-279527287381212329","Cara pakai ChatGPT untuk bisnis",["12584305019861140611","12331109663565799717","16962502285254589025","10987685484506219940","894629565299284472","17000586343754090540","1811656352871926653"]),
("p06-kartuthanks","450321647","6415977334287191351","Tips AI untuk jualan",["12468976920398368519","17820927938462580969","5204637507554601268","8584966110692253459","4575657877454123898","18137989257412435692","4867646727888315866"]),
("p07-supplier","450321670","-877384491624544276","AI untuk UMKM",["331941971468391496","931347276119147015","6465196461746079234","1218039945275537020","7505749646561226415","1077513136026515495","12067533433343865531"]),
("p08-survei","450321679","-1788150850514171508","Prompt AI bisnis",["2807559278612298686","5777838234225527995","8448261966992089867","17768358481198391348","7884890837379488133","529031841493883123","14632270277801199562"]),
("p09-fotonota","450321697","5170927060053281647","Cara pakai Claude untuk jualan",["8133450822506068979","9098329323701127241","2188001541509532910","11459684383341753837","1434418627106037205","12739357057091969552","12999791019291405751"]),
("p10-targetharian","450321722","-2844430006813175949","Cara pakai ChatGPT untuk bisnis",["9088943472960958979","7659241805743129466","11686152990739940791","6915890629109547857","8093137855916033963","15711778315486651451","8066051733113297225"]),
("p11-shift","450321734","-5391613988587811721","AI untuk UMKM",["1914016718575581426","8423130524512733431","12737469862916422773","1455313655218532327","4576217236192382843","9520409069167088309","7242684844712447863"]),
("p12-testimoni","450321763","7928793079598238797","Tips AI untuk jualan",["2074544435292703635","9907924600184654478","751807091216797749","12947197070362707993","660457199660676638","12030369514971522854","3670679874359585329"]),
("p13-produkbaru","450321773","-5716991396401558017","Prompt AI bisnis",["18425177844058446341","13552843375518767446","858707847363821029","10127007048420235638","15573144643809617310","16423400351835046128","5977024160436862791"]),
("p14-listinginggris","450321790","-6182587512338692949","Tips jualan online",["3317553694935687044","15955283844964990454","134145679613129398","14382088224402367816","12711620326825200519","17236896517296517250","12564070909017054777"]),
]
POOL=["tips AI untuk jualan","cara pakai ChatGPT untuk bisnis","cara pakai Claude untuk jualan","AI untuk UMKM","tips jualan online","prompt AI bisnis","prompt ChatGPT untuk jualan online","AI untuk toko online"]
strip=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s)).strip()
def cut(s,n=150): s=strip(s); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'…'
out=[]
for k,(slug,pid,uuid,kw,med) in enumerate(posts):
    p=P[slug]; c=p['cover']
    content=[f"{c['a']} {c['b']} - contoh {c['t']}",
     f"contoh chat dengan AI: {cut(p['bukti']['me'],120)}",
     f"{p['masalah']['a']} {p['masalah']['b']} " + ', '.join(i[1] for i in p['masalah']['items']),
     f"{p['trik']['a']} {p['trik']['b']} {cut(p['trik']['body'],110)}",
     "Sebelum lanjut, cek: "+' '.join(p['cek']),
     f"{p['hasil']['a']} {p['hasil']['b']} " + ', '.join(f"{a}: {b}" for a,b in p['hasil']['rows']),
     f"Prompt siap copas: {cut(p['prompt']['text'],120)}"]
    alts=[]
    for i,t in enumerate(content):
        kwa=POOL[(k*3+i)%len(POOL)]
        alts.append(f"{kwa[0].upper()+kwa[1:]} - {strip(t)}")
    text=f"{kw}: {p['cap']}"
    info=dict(autoPublish=True,descendants=[],draft=False,firstCommentText="",hasNotReadNotes=False,
      media=[M%m for m in med],mediaAltText=alts,providers=[{"network":"tiktok"}],
      publicationDate={"dateTime":p['when'],"timezone":"Asia/Bangkok"},shortener=False,smartLinkData={"ids":[]},text=text,
      twitterData={"type":"POST"},instagramData={"autoPublish":True,"isAiGenerated":False,"isPaidPartnership":False},
      tiktokData={"privacyOption":"PUBLIC_TO_EVERYONE","title":p['title'],"autoAddMusic":True,"photoCoverIndex":0})
    print("###",pid,uuid); print(json.dumps(info,ensure_ascii=False))
