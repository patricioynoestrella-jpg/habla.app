# revisa subdominios vivos e interesantes
import urllib.request, ssl
ctx = ssl._create_unverified_context()
palabras = ["dev","staging","stg","test","uat","admin","old","beta","preview","sandbox","internal","grafana","kibana","prometheus","jenkins","gitlab"]
subs = [l.strip() for l in open("subs.txt") if l.strip()]
interesantes = [s for s in subs if any(p in s for p in palabras)]
print(f"Total: {len(subs)}  Interesantes: {len(interesantes)}")
with open("vivos.txt","w") as out:
    for s in interesantes[:150]:
        url = "https://" + s
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5, context=ctx) as r:
                linea = f"{r.status} {url} -> {r.geturl()}"
        except Exception as e:
            codigo = getattr(e, "code", None)
            if not codigo: continue
            linea = f"{codigo} {url}"
        print(linea)
        out.write(linea+"\n")
