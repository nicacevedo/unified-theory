import sys, json, time, urllib.request, urllib.parse
for d in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
    for attempt in range(4):
        try:
            u="https://api.crossref.org/works/"+urllib.parse.quote(d,safe='/')+"?mailto=audit@example.org"
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lit-audit/0.1'}),timeout=30)
            m=json.load(r)['message']
            au='; '.join((a.get('given','')+' '+a.get('family','')).strip() for a in m.get('author',[])[:6])
            y=(m.get('issued',{}).get('date-parts') or [[None]])[0][0]
            print(f"{d} | {y} | {(m.get('title') or [''])[0][:110]} | {au} | {(m.get('container-title') or [''])[0]} {m.get('volume','')}({m.get('issue','')}) {m.get('page','') or m.get('article-number','')}",flush=True)
            break
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(5*(attempt+1)); continue
            print(f"{d} | ERROR {e}",flush=True); break
        except Exception as e:
            print(f"{d} | ERROR {e}",flush=True); break
    time.sleep(1.2)
