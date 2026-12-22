import urllib.request, json
URL="https://crypto.com/nft-api/graphql"
def q(vars):
    query="mutation requestResetPasswordV2($email: String!, $recaptcha: RecaptchaArgs!) { requestResetPasswordV2(email: $email, recaptcha: $recaptcha) { status token } }"
    data=json.dumps({"query":query,"variables":vars}).encode()
    req=urllib.request.Request(URL,data=data,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    print(urllib.request.urlopen(req).read().decode()[:800],"\n")

q({"email":"prueba@example.com","recaptcha":{}})
q({"email":"prueba@example.com","recaptcha":{"token":"x"}})
