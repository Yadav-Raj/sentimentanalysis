import math
from datetime import datetime, timezone
from .config import SOURCE_WEIGHTS, HALF_LIFE_DAYS
def freshness_decay(published_at, now=None):
    if not published_at: return 1.0
    if not now: now = datetime.now(timezone.utc)
    dt = max(0.0, (now - published_at).total_seconds()/86400.0)
    return 0.5 ** (dt / HALF_LIFE_DAYS)
def scale_compound_to_0_100(x: float) -> float: return (x + 1.0) * 50.0
def doc_weight(source_type: str, freshness: float, engagement: float = 0.0):
    w = SOURCE_WEIGHTS.get(source_type.lower(), 1.0); bonus = math.log1p(max(0.0, engagement))
    return w * freshness * (1.0 + 0.1 * bonus)
def aggregate_score(rows):
    prior_mean, prior_w = 50.0, 10.0
    if not rows: return {"score": prior_mean, "n": 0}
    tw = sum(r["weight"] for r in rows); 
    if tw == 0: return {"score": prior_mean, "n": len(rows)}
    ws = sum(r["score_0_100"]*r["weight"] for r in rows); mean = ws/tw
    smoothed = (mean*tw + prior_mean*prior_w)/(tw+prior_w)
    return {"score": smoothed, "n": len(rows)}
