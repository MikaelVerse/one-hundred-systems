"""Allow outbound URLs only when every resolved address is public."""
import ipaddress,socket
from urllib.parse import urlsplit
def resolve(host): return [i[4][0] for i in socket.getaddrinfo(host,None)]
def allowed(url,resolver=resolve):
    u=urlsplit(url)
    if u.scheme not in ("http","https") or not u.hostname: return False
    ips=resolver(u.hostname)
    return bool(ips) and all(ipaddress.ip_address(i).is_global for i in ips)
