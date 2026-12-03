import sys, json, time, urllib.request, urllib.parse
qs=["Still Thermodynamic cost and benefit of memory 2020","Sachdeva Mora Walczak Palmer Optimal prediction with resource constraints using the information bottleneck","Palmer Marre Berry Bialek Predictive information in a sensory population","Parrondo Horowitz Sagawa Thermodynamics of information Nature Physics","Wolpert The stochastic thermodynamics of computation 2019","Kolchinsky Wolpert Dependence of dissipation on the initial distribution over states","Creutzig Globerson Tishby Past-future information bottleneck in dynamical systems","Marzen Crutchfield Predictive rate-distortion for infinite-order Markov processes","Boyd Mandal Crutchfield Identifying functional thermodynamics in autonomous Maxwellian ratchets","Kempes Wolpert Cohen Perez-Mercader thermodynamic efficiency of computations made in cells across the range of life","Ito Sagawa Maxwell's demon in biochemical signal transduction with feedback loop","Conte Thermodynamic computing 2019 arXiv","Tanaka Recent advances in physical reservoir computing: A review","Bialek Nemenman Tishby Predictability, complexity, and learning"]
for q in qs:
    u="https://api.crossref.org/works?rows=1&query.bibliographic="+urllib.parse.quote(q)+"&mailto=audit@example.org"
    for a in range(3):
        try:
            m=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lit-audit/0.1'}),timeout=30))['message']['items'][0]
            au='; '.join(x.get('family','') for x in m.get('author',[])[:4])
            print(f"{(m.get('issued',{}).get('date-parts') or [[None]])[0][0]} | {(m.get('title') or [''])[0][:85]} | {au} | {(m.get('container-title') or [''])[0]} {m.get('volume','')} {m.get('page','') or m.get('article-number','')} | {m.get('DOI')}"); break
        except urllib.error.HTTPError as e:
            time.sleep(6)
        except Exception as e: print("ERR",q,e); break
    time.sleep(2)
