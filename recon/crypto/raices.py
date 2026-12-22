import subprocess
urls=[
"https://app-api.nft.crypto.com",
"https://api.nft.crypto.com",
"https://deriv-api.crypto.com",
"https://deriv-web-api.crypto.com",
"https://crypto-coin-info-api.crypto.com",
"https://crypto-i2c-core-api.crypto.com",
"https://chat.crypto.com",
]
for u in urls:
    print("\n===",u,"===")
    r=subprocess.run(["curl","-sk","-m","10","-w","\nCODIGO:%{http_code} TIPO:%{content_type} TAM:%{size_download}\n","-H","User-Agent: Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120.0 Mobile Safari/537.36",u+"/"],capture_output=True,text=True)
    print(r.stdout[:700])
