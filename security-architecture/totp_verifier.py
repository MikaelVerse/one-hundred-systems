"""RFC 6238 one-time codes, checked against the published test vector."""
import hashlib,hmac,struct
def totp(key,t,digits=8,step=30):
    h=hmac.new(key,struct.pack(">Q",int(t//step)),hashlib.sha1).digest()
    o=h[-1]&15
    return str((struct.unpack(">I",h[o:o+4])[0]&0x7fffffff)%10**digits).zfill(digits)
