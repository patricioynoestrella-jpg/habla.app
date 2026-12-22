import re
txt=open('operaciones.txt').read()
for op in re.split(r'\n### ',txt):
    m=re.match(r'(\S+)\n\s*(query|mutation)\s+\S+(\([^)]*\))?',op)
    if not m: continue
    nombre,tipo,args=m.groups()
    if tipo=='mutation' and not (args and '!' in args):
        print(nombre, args or "")
