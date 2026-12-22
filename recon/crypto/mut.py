import urllib.request, json
URL="https://crypto.com/nft-api/graphql"
def q(nombre,query):
    data=json.dumps({"query":query}).encode()
    req=urllib.request.Request(URL,data=data,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    try: r=urllib.request.urlopen(req,timeout=10).read().decode()
    except Exception as e: r=str(e)
    print(nombre,"->",r[:300])

q("GenerateExternalConnectionSecretKey","mutation GenerateExternalConnectionSecretKey { generateExternalConnectionSecretKey { expireAt secretKey } }")
q("prepareClientOtp","mutation prepareClientOtp { prepareClientOtp }")
q("prepareEmailOtp","mutation prepareEmailOtp { prepareEmailOtp }")
q("refreshToken","mutation refreshToken { refreshToken { token } }")
q("getQrCodeLoginStatus","mutation getQrCodeLoginStatus { getQrCodeLoginStatus { status } }")
q("UpdateProfile","mutation UpdateProfile($bio: String) { updateProfile(bio: $bio) { username bio } }")
