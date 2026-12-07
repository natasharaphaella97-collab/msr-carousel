import json, sys, re
sys.path.insert(0,'.')
from seo_src79 import P as P79, IDS14
D=json.load(open('desc.json'))
B='https://raw.githubusercontent.com/natasharaphaella97-collab/msr-carousel/main/'
posts=[]
# 7-9
for p in P79:
    pre='tt' if p['net']=='tt' else 'ig'
    posts.append(dict(p, media=[f"{B}{p['folder']}/{pre}-{i}.jpg" for i in range(1,p['n']+1)]))
# 10-13
raw=json.loads(json.load(open('/tmp/claude-tool-results/59aeabf6-b371-548f-981c-b3a0295ff82c/toolu_01E2nJfuhUAu5YRhD1AfnFe6-2ce93328.json'))[0]['text'])['data']
K={"446339445":"tt|2026-12-10-istilah-carport","446339471":"tt|2026-12-10-istilah-carport","446339492":"tt|2026-12-10-tebak-batang-per-ton",
"446339500":"tt|2026-12-11-istilah-sambungan","446340287":"tt|2026-12-11-kaprah-siku","446340301":"tt|2026-12-12-istilah-mezanin","446340320":"tt|2026-12-12-tebak-berat-siku",
"446340334":"tt|2026-12-13-istilah-pagar-2","446340362":"tt|2026-12-13-kaprah-wiremesh","453334670":"ig|ba-2026-12-11-ig-tebak-per-ton",
"453334691":"ig|ba-2026-12-12-ig-panduan-siku-lubang","453334712":"ig|ba-2026-12-13-ig-ketuker-kawat"}
for r in raw:
    if str(r['id']) in K:
        nets=[x['network'] for x in r['providers']]
        posts.append(dict(id=str(r['id']),uuid=r['uuid'],dt=r['publicationDate']['dateTime'],net='tt' if 'tiktok' in nets else 'ig',
            media=r['media'],text=r['text'],dkey=K[str(r['id'])],title=(r.get('tiktokData') or {}).get('title')))
# 14-20
W=json.load(open('/home/claude/msr-carousel/_tools/ba/week7.json'))
ids={(d,k):(i,u) for d,k,i,u in IDS14}
for w in W:
    k='ig' if w['net']=='ig' else ('tt10' if w['time']=='10:00' else 'tt18')
    i,u=ids[(w['date'],k)]
    posts.append(dict(id=i,uuid=u,dt=f"{w['date']}T{w['time']}:00",net=w['net'],media=[f"{B}{w['slug']}/{w['pre']}-{j}.jpg" for j in range(1,w['n']+1)],
        text=w['text'],dkey=f"{w['net']}|{w['slug']}",title=w['title']))
posts.sort(key=lambda p:(p['dt'],p['net']))
from ids_new import NEW
CAPGEN=["Toko besi Sidoarjo","Toko besi Taman Sidoarjo","Distributor besi Sidoarjo"]
ALTGEN=["toko besi Sidoarjo","toko besi Taman Sidoarjo","distributor besi Sidoarjo","toko besi terdekat Sidoarjo","toko besi dekat Surabaya","jual besi Sidoarjo"]
def prod(t):
    t=t.lower(); c=[]; a=[]
    if 'hollow' in t: c.append("Jual hollow galvanis Sidoarjo"); a.append("jual hollow galvanis Sidoarjo")
    if any(x in t for x in ['besi beton','wiremesh','besi 10','besi 16','besi 8','begel','tulangan']): c.append("Jual besi beton Sidoarjo"); a.append("jual besi beton Sidoarjo")
    if re.search(r'\bwf\b',t): c.append("Jual besi WF Sidoarjo"); a.append("jual besi WF Sidoarjo")
    if 'baja ringan' in t: c.append("Toko baja ringan Sidoarjo"); a.append("toko baja ringan Sidoarjo")
    if re.search(r'\bplat\b',t) and 'siku lubang' not in t: a.append("jual plat besi Sidoarjo")
    return c,a
prev=None; gi=0
for n,p in enumerate(posts):
    desc=D[p['dkey']]; cover=desc[0]
    c,a=prod(cover+' '+p['text'].split('\n')[0])
    cands=c+CAPGEN[gi%3:]+CAPGEN[:gi%3]; gi+=1
    kw=next(x for x in cands if x!=prev); prev=kw
    p['text']=f"{kw}: {p['text']}"
    p['id']=NEW[(p['dt'],p['net'])]
    pool=a+[g for g in ALTGEN[n%6:]+ALTGEN[:n%6]]
    alts=[]
    for i,dsc in enumerate(desc):
        if 0<i<len(desc)-1 and len(dsc)<22: dsc=f"{cover.rstrip('?')} – {dsc[0].lower()+dsc[1:] if dsc[1:2].islower() else dsc}"
        if i==len(desc)-1: dsc=f"{cover} (Raya Taman 33 Sidoarjo)"
        alts.append(f"{pool[i%len(pool)]} - {dsc} | Bintang Abadi")
    assert len(alts)==len(p['media']),p['dkey']
    assert len(set(alts[:len(pool)] and [x.split(' - ')[0] for x in alts]))>=min(len(pool),len(alts)),p['dkey']
    info={'autoPublish':True,'draft':False,'descendants':[],'firstCommentText':'','hasNotReadNotes':False,'shortener':False,'smartLinkData':{'ids':[]},
      'publicationDate':{'dateTime':p['dt'],'timezone':'Asia/Bangkok'},'media':p['media'],'mediaAltText':alts,'text':p['text']}
    if p['net']=='tt':
        info|={'providers':[{'network':'tiktok'}],'tiktokData':{'disableComment':False,'disableDuet':False,'disableStitch':False,'privacyOption':'PUBLIC_TO_EVERYONE','commercialContentThirdParty':False,'commercialContentOwnBrand':False,'title':p['title'],'autoAddMusic':True,'photoCoverIndex':0,'isAigc':False}}
    else:
        info|={'providers':[{'network':'instagram'},{'network':'facebook'}],'instagramData':{'type':'POST','showReelOnFeed':True,'isAiGenerated':False},'facebookData':{'type':'POST'}}
    print(f"U {p['id']} {p['uuid']}"); print(json.dumps(info,ensure_ascii=False))
