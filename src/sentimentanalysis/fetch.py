import time, random, requests
from .storage import cache_get, cache_put
UA = "Mozilla/5.0 (compatible; sentimentanalysis/1.0)"
def fetch(url, use_cache=True, timeout=20):
    if use_cache:
        c = cache_get(url)
        if c: return c["html"]
    r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout)
    cache_put(url, r.status_code, r.headers, r.text)
    time.sleep(random.uniform(0.5, 1.2))
    return r.text
