import sys, json, time, urllib.request, urllib.parse
qs=["Heller On stochastic processes derived from Markov chains 1965","Gilbert On the identifiability problem for functions of finite Markov chains 1959","Kesidis Walrand Relative entropy between Markov transition rate matrices","DeGroot Uncertainty, information, and sequential experiments","Carlyle Paz Realizations by stochastic finite automata","Keyes Landauer Minimal energy dissipation in logic","Landauer Energy requirements in communication 1987","Barton Sontag The energy costs of insulators in biochemical networks","Deng Mehta Meyn Optimal Kullback-Leibler aggregation via spectral theory of Markov chains","Hellman Cover Comments on automata in random media"]
for q in qs:
    u="https://api.crossref.org/works?rows=1&query.bibliographic="+urllib.parse.quote(q)+"&mailto=audit@example.org"
    try:
        m=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lit-audit/0.1'}),timeout=30))['message']['items'][0]
        au='; '.join(a.get('family','') for a in m.get('author',[])[:4])
        print(f"Q: {q[:45]} -> {(m.get('issued',{}).get('date-parts') or [[None]])[0][0]} | {(m.get('title') or [''])[0][:80]} | {au} | {(m.get('container-title') or [''])[0]} {m.get('volume','')} {m.get('page','')} | {m.get('DOI')}")
    except Exception as e: print("Q:",q,"ERR",e)
    time.sleep(1.5)
for d in ["10.1103/7nds-tjr8","10.1103/g875-ldn5"]:
    m=json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/"+d+"?mailto=audit@example.org",headers={'User-Agent':'lit-audit/0.1'}),timeout=30))['message']
    print(d, m.get('published-online',m.get('published',{})).get('date-parts'), [a.get('family') for a in m.get('author',[])], (m.get('container-title') or [''])[0], m.get('volume'), m.get('article-number'))
    time.sleep(1.5)
