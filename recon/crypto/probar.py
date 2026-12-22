import urllib.request, json
URL="https://crypto.com/nft-api/graphql"
def q(query, variables=None):
    data=json.dumps({"query":query,"variables":variables or {}}).encode()
    req=urllib.request.Request(URL,data=data,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    print(urllib.request.urlopen(req).read().decode()[:1200],"\n")

print("--- 1. publico normal ---")
q("query User($id: ID!) { public { user(id: $id) { id username displayName verified croWalletAddress } } }",{"id":"cryptocomnft"})

print("--- 2. campos privados ---")
q("query User($id: ID!) { public { user(id: $id) { id username email phoneNumber antiPhishingCode croUserUUID segmentUserId countryCode } } }",{"id":"cryptocomnft"})
