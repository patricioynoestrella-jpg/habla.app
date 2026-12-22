import urllib.request, json
URL="https://crypto.com/nft-api/graphql"
def q(nombre,query):
    data=json.dumps({"query":query}).encode()
    req=urllib.request.Request(URL,data=data,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    try: r=urllib.request.urlopen(req,timeout=10).read().decode()
    except Exception as e: r=str(e)
    # no imprimir secretos completos
    print(nombre,"->",r[:250])

q("prepareClientOtp","mutation prepareClientOtp { prepareClientOtp { secret uri } }")
q("prepareEmailOtp","mutation prepareEmailOtp { prepareOtp { success } }")
q("qrCodeLoginStatus","mutation getQrCodeLoginStatus { qrCodeLoginStatus { status } }")
