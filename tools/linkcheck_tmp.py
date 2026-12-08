import json, urllib.request, concurrent.futures as cf, ssl
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36','Accept':'text/html,*/*'}
CAND={
'archives':{'nfai':['https://nfdcindia.com/nfai/','https://www.nfaipune.gov.in/','https://nfai.nfdcindia.com/'],'ksa':['https://karnatakaarchives.gov.in/','https://karnatakastatearchives.gov.in/'],
 'agi':['https://www.cultura.gob.es/cultura/areas/archivos/mc/archivos/agi/portada.html'],'agn-mx':['https://www.gob.mx/agn'],'ahpn':['https://ahpn.lib.utexas.edu/','https://archivohistoricopn.org/'],
 'nasa':['https://www.nationalarchives.gov.za/','http://www.national.archives.gov.za/'],'knads':['https://www.archives.go.ke/','https://archives.go.ke/'],'timbuktu':['https://ieahab.org/'],
 'dak':['https://www.darelkotob.gov.eg/','http://www.darelkotob.gov.eg/'],'malu':['https://malayalamuniversity.edu.in/'],'milli':['https://www.milliarchives.org/','https://milliarchives.org/'],
 'archivenepal':['https://www.archivenepal.org/','https://archivenepal.org/'],'nan':['https://narchives.gov.np/','https://www.narchives.gov.np/','https://nationalarchives.gov.np/'],
 'mhsa':['https://archives.maharashtra.gov.in/'],'wbsa':['https://wbsa.gov.in/','https://wbarchives.gov.in/'],'klsa':['https://keralaarchives.org/','https://archives.kerala.gov.in/'],
 'tgsa':['https://tsarchives.telangana.gov.in/','https://archives.telangana.gov.in/'],'goaa':['https://archives.goa.gov.in/','https://goaarchives.goa.gov.in/'],'dla':['https://archives.delhi.gov.in/'],
 'ahn':['https://www.cultura.gob.es/cultura/areas/archivos/mc/archivos/ahn/portada.html'],'naz-ng':['https://nationalarchives.gov.ng/'],'praad':['https://praad.gov.gh/','https://www.praad.gov.gh/'],
 'tca':['https://www.tata.com/about-us/tata-group-our-heritage/tata-central-archives','https://www.tatacentralarchives.com/'],'godrej':['https://www.godrejarchives.com/','https://archives.godrej.com/'],
 'coke':['https://www.coca-colacompany.com/about-us/history'],'gff':['https://www.gosfilmofond.ru/','http://www.gosfilmofond.ru/'],'cao':['https://www.fespaco.org/'],
 'nap':['https://nap.gov.pk/','http://www.nap.gov.pk/']},
'museums':{'colombo':['https://www.museum.gov.lk/','http://www.museum.gov.lk/']},
'galleries':{'das':['https://www.dhakaartsummit.org/'],'lwac':['https://lionelwendt.org/','https://www.lionelwendt.org/'],'siddhartha':['https://www.siddharthaartgallery.com/','https://siddharthaartgallery.com/'],
 'cemeti':['https://cemeti.org/','https://www.cemeti.org/'],'dakart':['https://biennaledakar.org/','https://www.biennaledakar.org/'],'cca-lagos':['https://ccalagos.org/','https://www.ccalagos.org/'],'townhouse':['https://townhousegallery.org/','http://www.thetownhousegallery.com/']},
'libraries':{'sarasvati':['https://www.sarasvatimahal.in/','https://sarasvatimahal.in/'],'kscl':['https://statelibrary.kerala.gov.in/','https://www.statelibrary.kerala.gov.in/'],
 'scl-blr':['https://www.karnatakapubliclibrary.gov.in/','https://karnatakapubliclibrary.gov.in/'],'ppl':['https://punjabpubliclibrary.gop.pk/','https://ppl.punjab.gov.pk/'],
 'tianyi':['http://www.tianyige.com.cn/','https://www.tianyige.com.cn/'],'haidara':['https://savamadci.org/','https://www.savamadci.org/']}}
def check(u):
    try:
        ctx=ssl.create_default_context()
        with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25,context=ctx) as r: return r.status, r.geturl()
    except urllib.error.HTTPError as e: return e.code, ''
    except Exception as e:
        try:
            ctx=ssl._create_unverified_context()
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25,context=ctx) as r: return f'{r.status}-badcert', r.geturl()
        except Exception as e2: return 'ERR '+str(e2)[:50], ''
jobs=[]
for r in CAND:
    rows=json.load(urllib.request.urlopen(f'https://raw.githubusercontent.com/omshivaprakash/wall-of-{r}/claude/project-thread-94njka/data/{r}.json'))[r]
    for a in rows:
        if a.get('url'): jobs.append((r,a['id'],'cur',a['url']))
        for u in CAND[r].get(a['id'],[]): jobs.append((r,a['id'],'cand',u))
with cf.ThreadPoolExecutor(16) as ex:
    res=list(ex.map(lambda j: (*j,*check(j[3])), jobs))
for x in res: print('\t'.join(map(str,x)))
