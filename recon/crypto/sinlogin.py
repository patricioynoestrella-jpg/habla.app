import re, urllib.request, json
URL="https://crypto.com/nft-api/graphql"
txt=open('operaciones.txt').read()
ops=re.split(r'\n### ',txt)
candidatas=[]
for op in ops:
    m=re.match(r'(\S+)\n\s*(query)\s+(\S+?)(\([^)]*\))?\s*\{',op)
    if not m: continue
    nombre,_,_,args=m.groups()
    if args and '!' in args: continue  # necesita variables
    if 'public' in op[:300]: continue  # ya sabemos que es publica
    # cuerpo hasta el final de la operacion
    cuerpo=op.split('\n',1)[1].strip()
    if '...' in cuerpo: continue  # trae fragment, saltar por ahora
    candidatas.append((nombre,cuerpo))

print("a probar:",len(candidatas))
for nombre,cuerpo in candidatas:
    data=json.dumps({"query":cuerpo}).encode()
    req=urllib.request.Request(URL,data=data,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    try:
        r=urllib.request.urlopen(req,timeout=10).read().decode()
    except Exception as e:
        r=str(e)
    estado="UNAUTHORIZED" if "UNAUTHORIZED" in r else r[:200]
    print(nombre,"->",estado)
