js=open('main.js',errors='ignore').read()
for n in ["ExternalConnectionSecretKey","getCreditCards","getMe","getUserMFAConfig"]:
    i=js.find(n)
    print("\n===",n,"pos",i,"===")
    print(repr(js[max(0,i-200):i+800]))
