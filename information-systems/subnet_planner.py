"""Carve a network block into right-sized, non-overlapping subnets."""
import ipaddress
def plan(block,needs):
    net=ipaddress.ip_network(block); at=int(net.network_address); out={}
    for name,hosts in sorted(needs.items(),key=lambda x:-x[1]):
        bits=(hosts+1).bit_length()
        size=1<<bits
        at=(at+size-1)//size*size
        if at+size-1>int(net.broadcast_address): raise ValueError("block too small")
        out[name]=f"{ipaddress.ip_address(at)}/{32-bits}"; at+=size
    return out
