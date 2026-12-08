import json, urllib.request, concurrent.futures as cf, ssl
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36','Accept':'text/html,*/*'}
CAND={'archives':{'ksa':['https://karnatakastatearchives.karnataka.gov.in/','https://archives.karnataka.gov.in/','https://kannadaarchives.karnataka.gov.in/'],
 'wbsa':['https://wbsa.wb.gov.in/','https://wbarchives.wb.gov.in/'],'tgsa':['https://tgarchives.telangana.gov.in/','https://telanganaarchives.gov.in/'],
 'goaa':['https://daa.goa.gov.in/','https://dam.goa.gov.in/','https://archaeology.goa.gov.in/'],'knads':['https://knads.go.ke/','https://www.knads.go.ke/','https://archives.go.ke/index.php'],
 'nab':['https://nanl.gov.bd/','https://nab.gov.bd/','https://www.nanl.gov.bd/'],'tnsa':['https://www.tnarchives.tn.gov.in/','https://tnarchives.tn.gov.in/','https://archives.tn.gov.in/'],
 'godrej':['https://www.godrej.com/godrej-archives','https://www.godrejarchives.com/'],'nap':['http://www.nap.gov.pk/','https://nap.gov.pk/'],'nan':['https://narchives.gov.np/'],
 'mhsa':['https://archives.maharashtra.gov.in/','https://maharashtraarchives.gov.in/'],'praad':['https://praad.gov.gh/'],'nai':['https://nationalarchives.nic.in/'],'milli':['https://milliarchives.in/']},
'galleries':{'das':['https://dhakaartsummit.org/','https://www.dhakaartsummit.org/'],'townhouse':['https://www.townhousegallery.net/','https://townhousegallery.net/'],
 'kcp':['https://karnatakachitrakalaparishath.com/','https://www.karnatakachitrakalaparishath.com/','https://kcp.org.in/'],'gni':['https://galnasonline.id/','https://galeri-nasional.or.id/','https://galnas.id/'],
 'nubuke':['https://nubukefoundation.org/','https://www.nubukefoundation.org/'],'khoj':['https://khojworkshop.org/','https://www.khojworkshop.org/'],'cemeti':['https://cemeti.institute/','https://cemeti.id/']},
'libraries':{'scl-blr':['https://karnatakapubliclibrary.gov.in/','https://www.karnatakapubliclibrary.gov.in/'],'ppl':['https://punjabpubliclibrary.org/','https://www.punjabpubliclibrary.org/'],
 'raza':['http://razalibrary.gov.in/','https://www.razalibrary.gov.in/'],'jaffna':['https://jaffnalibrary.lk/','https://www.jaffnalibrary.lk/'],'vasconcelos':['https://bibliotecavasconcelos.gob.mx/'],
 'sarasvati':['https://www.sarasvatimahal.in/'],'kscl':['https://statelibrary.kerala.gov.in/'],'asiatic-kol':['https://asiaticsocietykolkata.org/']},
'museums':{'nmiran':['http://www.nationalmuseumofiran.ir/en','https://irannationalmuseum.ir/']}}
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
        for u in CAND[r].get(a['id'],[]): jobs.append((r,a['id'],'cand',u))
with cf.ThreadPoolExecutor(16) as ex:
    res=list(ex.map(lambda j: (*j,*check(j[3])), jobs))
for x in res: print('\t'.join(map(str,x)))
