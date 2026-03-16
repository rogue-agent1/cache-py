#!/usr/bin/env python3
"""Cache implementations — LRU, LFU, TTL."""
import time,collections,argparse
class TTLCache:
    def __init__(s,ttl=60,maxsize=100): s.ttl=ttl;s.maxsize=maxsize;s.cache={};s.times={}
    def get(s,k):
        if k in s.cache and time.time()-s.times[k]<s.ttl: return s.cache[k]
        s.cache.pop(k,None);s.times.pop(k,None);return None
    def set(s,k,v):
        if len(s.cache)>=s.maxsize:
            oldest=min(s.times,key=s.times.get);del s.cache[oldest];del s.times[oldest]
        s.cache[k]=v;s.times[k]=time.time()
    def stats(s):
        valid=sum(1 for k in s.cache if time.time()-s.times[k]<s.ttl)
        return {"total":len(s.cache),"valid":valid,"expired":len(s.cache)-valid}
class LFUCache:
    def __init__(s,maxsize=100): s.maxsize=maxsize;s.cache={};s.freq=collections.Counter()
    def get(s,k):
        if k in s.cache: s.freq[k]+=1;return s.cache[k]
        return None
    def set(s,k,v):
        if len(s.cache)>=s.maxsize:
            lfu=min(s.freq,key=s.freq.get);del s.cache[lfu];del s.freq[lfu]
        s.cache[k]=v;s.freq[k]=1
def main():
    p=argparse.ArgumentParser();p.add_argument("--demo",action="store_true")
    a=p.parse_args()
    if a.demo:
        c=TTLCache(ttl=1)
        c.set("a",1);c.set("b",2);print(f"Get a: {c.get('a')}")
        time.sleep(1.1);print(f"Get a (expired): {c.get('a')}")
        print(f"Stats: {c.stats()}")
if __name__=="__main__": main()
