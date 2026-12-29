"""Resolve user-supplied paths and refuse anything that escapes the base directory."""
import os
def safe_join(base,user):
    base=os.path.realpath(base)
    path=os.path.realpath(os.path.join(base,user))
    if os.path.commonpath([base,path])!=base: raise ValueError("path escapes base")
    return path
