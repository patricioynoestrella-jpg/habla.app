import subprocess, json
q='{"query":"{__schema{queryType{name} mutationType{name} types{name kind}}}"}'
for host in ["api.nft.crypto.com","app-api.nft.crypto.com"]:
    print("\n===",host)
    out=subprocess.run(["curl","-sk","-X","POST",f"https://{host}/graphql","-H","Content-Type: application/json","-d",q],capture_output=True,text=True).stdout
    print(out[:1000])
    open(host+".json","w").write(out)
