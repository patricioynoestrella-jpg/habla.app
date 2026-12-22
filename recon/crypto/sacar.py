import re
js=open('main.js',errors='ignore').read()
# busca template strings con query/mutation
pat=re.compile(r'(query|mutation)\s+([A-Za-z0-9_]+)[^`]{0,3000}?\}',re.S)
vistos={}
for m in re.finditer(r'`\s*((?:query|mutation)\s+[A-Za-z0-9_]+.*?)`',js,re.S):
    txt=m.group(1).strip()
    nombre=re.match(r'(?:query|mutation)\s+([A-Za-z0-9_]+)',txt)
    if nombre and nombre.group(1) not in vistos:
        vistos[nombre.group(1)]=txt

print(f"extraidas: {len(vistos)}")
for n in ["ExternalConnectionSecretKey","getCreditCards","getUserMFAConfig","getAuditSecuritySetting","withdrawalWallets","accountBalanceQuery","getMe","ipAddress","getMyWallets"]:
    print("\n===",n,"===")
    print(vistos.get(n,"NO ENCONTRADA en template, buscar manual")[:1500])

with open("operaciones.txt","w") as f:
    for n,t in sorted(vistos.items()):
        f.write(f"\n\n### {n}\n{t}\n")
