"""Crash-safe key-value store: log first, verify checksums, ignore a torn final write."""
import json,os,zlib
class Store:
    def __init__(self,path):
        self.path,self.data=path,{}
        if os.path.exists(path):
            good=0
            with open(path,"rb") as f:
                for line in f:
                    try:
                        crc,body=line.rstrip(b"\n").split(b" ",1)
                        if not line.endswith(b"\n") or int(crc)!=zlib.crc32(body): break
                    except ValueError: break
                    k,v=json.loads(body); self.data[k]=v; good+=len(line)
            os.truncate(path,good)
    def put(self,k,v):
        body=json.dumps([k,v]).encode()
        with open(self.path,"ab") as f:
            f.write(b"%d %s\n"%(zlib.crc32(body),body)); f.flush(); os.fsync(f.fileno())
        self.data[k]=v
