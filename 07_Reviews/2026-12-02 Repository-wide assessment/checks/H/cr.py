import sys, json, urllib.request, urllib.parse, concurrent.futures as cf
dois=[l.strip() for l in open(sys.argv[1]) if l.strip()]
def get(d):
    try:
        u="https://api.crossref.org/works/"+urllib.parse.quote(d,safe='/')
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lit-audit/0.1'}),timeout=30)
        m=json.load(r)['message']
        au='; '.join((a.get('given','')+' '+a.get('family','')).strip() for a in m.get('author',[])[:6])
        y=(m.get('issued',{}).get('date-parts') or [[None]])[0][0]
        return f"{d} | {y} | {(m.get('title') or [''])[0][:110]} | {au} | {(m.get('container-title') or [''])[0]} {m.get('volume','')}({m.get('issue','')}) {m.get('page','') or m.get('article-number','')}"
    except Exception as e:
        return f"{d} | ERROR {e}"
with cf.ThreadPoolExecutor(6) as ex:
    for line in ex.map(get,dois): print(line)
