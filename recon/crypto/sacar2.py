import re, codecs
js=open('main.js',errors='ignore').read()
# saca strings entre [" ... "] que traigan query/mutation/fragment
chunks=re.findall(r'\["((?:\\.|[^"\\])*)"',js)
vistos={}
for c in chunks:
    try: txt=codecs.decode(c,'unicode_escape')
    except: continue
    m=re.search(r'\b(query|mutation|fragment)\s+([A-Za-z0-9_]+)',txt)
    if m and m.group(2) not in vistos:
        vistos[m.group(2)]=txt.strip()
print("extraidas:",len(vistos))
with open("operaciones.txt","w") as f:
    for n,t in sorted(vistos.items()):
        f.write(f"\n\n### {n}\n{t}\n")
for n in ["ExternalConnectionSecretKey","GenerateExternalConnectionSecretKey","getCreditCards","getUserMFAConfig","updateUserMFAConfig","getMyWallets"]:
    print("\n===",n,"===\n",vistos.get(n,"NO"))
