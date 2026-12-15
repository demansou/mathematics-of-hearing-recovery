"""Optional public metadata refresh. Run from atlas/ with a local cache folder."""
import concurrent.futures, json, pathlib, sys, time, urllib.request, urllib.parse
base = pathlib.Path(sys.argv[1])
base.mkdir(exist_ok=True, parents=True)
seeds = ['W2916710245','W2587964467','W4310215443','W4401134603','W2757504816']
queries = ['"adenosine" AND "A2B" AND "kidney"','"adenosine" AND "A2B" AND "lung"','"adenosine" AND "A2B" AND "intestine"','"adenosine" AND "A2B" AND "bone"','"BAY 60-6583"','"NECA" AND "A2B"','"PSB-1115"','"adenosine deaminase" AND "fibrosis"']
fields = 'id,title,doi,publication_year,referenced_works'
def get(key,query):
    path=base/(key+'.json')
    if path.exists(): return json.loads(path.read_text())
    for n in range(4):
        try:
            with urllib.request.urlopen('https://api.openalex.org/works'+query,timeout=40) as f:
                obj=json.load(f)
            path.write_text(json.dumps(obj))
            return obj
        except Exception as e:
            if n==3: raise
            time.sleep(2**n)
def download(task):
    key,query=task
    info=get(key,query)
    print(key,info.get('meta',{}).get('count','ok'),flush=True)
    if key.startswith('W') and 'meta' in info:
        for page in range(2,(info['meta']['count']+99)//100+1):
            get(key+'_'+str(page),query+'&page='+str(page))
def refresh():
    tasks=[(k+'_'+f,'?filter='+f+':'+k+'&per_page=100&select='+fields) for k in seeds for f in ('cited_by','cites')]
    tasks.extend(('q'+str(i),'?filter=title_and_abstract.search:'+urllib.parse.quote(q)+'&sort=cited_by_count:desc&per_page=40&select='+fields+',abstract_inverted_index,type') for i,q in enumerate(queries))
    with concurrent.futures.ThreadPoolExecutor(3) as ex: list(ex.map(download,tasks))
if __name__=='__main__': refresh()

def enrich():
    ids=set(json.loads(pathlib.Path('../research/snapshot.json').read_text())['records'])
    for path in sorted(base.glob('W*_*.json')):
        ids.update(w['id'].split('/')[-1] for w in json.loads(path.read_text())['results'])
    ids=sorted(ids)
    tasks=[('meta'+str(i//75),'?filter=openalex:'+ '|'.join(ids[i:i+75])+'&per_page=100&select='+fields+',abstract_inverted_index,type') for i in range(0,len(ids),75)]
    with concurrent.futures.ThreadPoolExecutor(3) as ex: list(ex.map(download,tasks))
if __name__=='__main__': enrich()

if __name__=='__main__' and not (base/'sd.xlsx').exists():
    urllib.request.urlretrieve('https://df6sxcketz7bb.cloudfront.net/manuscripts/180000/180315/jci.insight.180315.sdval.xlsx',base/'sd.xlsx')
