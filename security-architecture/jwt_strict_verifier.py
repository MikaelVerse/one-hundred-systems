"""HS256 token verification that pins the algorithm and requires expiry."""
import base64,hashlib,hmac,json
def enc(b): return base64.urlsafe_b64encode(b).rstrip(b"=").decode()
def dec(s): return base64.urlsafe_b64decode(s+"="*(-len(s)%4))
def sign(claims,key):
    body=enc(json.dumps({"alg":"HS256"}).encode())+"."+enc(json.dumps(claims).encode())
    return body+"."+enc(hmac.new(key,body.encode(),hashlib.sha256).digest())
def verify(token,key,now):
    h,c,s=token.split(".")
    if json.loads(dec(h)).get("alg")!="HS256": raise ValueError("algorithm")
    if not hmac.compare_digest(dec(s),hmac.new(key,f"{h}.{c}".encode(),hashlib.sha256).digest()): raise ValueError("signature")
    claims=json.loads(dec(c))
    if claims.get("exp",0)<=now: raise ValueError("expired")
    return claims
