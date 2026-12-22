import subprocess
bases=[
"https://app-api.nft.crypto.com",
"https://api.nft.crypto.com",
"https://deriv-api.crypto.com",
"https://deriv-web-api.crypto.com",
"https://crypto-coin-info-api.crypto.com",
"https://crypto-i2c-core-api.crypto.com",
]
rutas=["/docs","/swagger","/swagger-ui.html","/swagger.json","/openapi.json","/api-docs","/v1","/v2","/api","/api/v1","/health","/healthz","/version","/.well-known/openapi.json","/graphql","/actuator/health"]
for b in bases:
    print("\n===",b)
    for r in rutas:
        out=subprocess.run(["curl","-sk","-m","8","-o","/dev/null","-w","%{http_code} %{size_download} %{content_type}",b+r],capture_output=True,text=True).stdout
        codigo=out.split()[0]
        if codigo not in ("404","403"):
            print(r,out)
