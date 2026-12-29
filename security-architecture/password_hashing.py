"""Salted scrypt password storage with constant-time verification."""
import hashlib,hmac,os
def make(pw,salt=None):
    salt=salt or os.urandom(16)
    return salt+hashlib.scrypt(pw.encode(),salt=salt,n=2**14,r=8,p=1)
def check(pw,stored): return hmac.compare_digest(make(pw,stored[:16]),stored)
