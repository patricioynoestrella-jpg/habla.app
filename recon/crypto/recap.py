js=open('main.js',errors='ignore').read()
import re
for m in re.finditer(r'recaptcha',js):
    s=js[max(0,m.start()-120):m.start()+200]
    if 'token' in s or 'Recaptcha' in s:
        print(repr(s),"\n---")
