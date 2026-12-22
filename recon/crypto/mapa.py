import re
txt=open('operaciones.txt').read()
ops=re.split(r'\n### ',txt)
pub=[]; priv=[]; con_user=[]
for op in ops:
    m=re.match(r'(\S+)\n\s*(query|mutation)\s+\S+(\([^)]*\))?',op)
    if not m: continue
    nombre,tipo,args=m.groups()
    if 'public' in op[:300]: pub.append(nombre)
    else: priv.append((tipo,nombre))
    if args and re.search(r'\$(userId|username|ownerId|creatorId)',args):
        con_user.append((nombre,args.strip()))
print("PUBLICAS:",len(pub)); print(pub)
print("\nCON userId/username de parametro:")
for n,a in con_user: print(n,a)
