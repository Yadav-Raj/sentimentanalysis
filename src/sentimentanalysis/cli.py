import argparse, yaml, pandas as pd, json
from datetime import datetime, timezone
from urllib.parse import urlparse
from .fetch import fetch
from .parse import extract_main_text, try_extract_date
from .classify import sentiment_score
from .score import freshness_decay, scale_compound_to_0_100, doc_weight, aggregate_score
def classify_source_type(url: str, declared: str|None):
    if declared: return declared.lower()
    host = urlparse(url).netloc.lower()
    if "reddit.com" in host or "forum" in host: return "forum"
    if host.endswith(".gov") or "bmj.com" in host or "nih.gov" in host: return "research"
    if any(k in host for k in ["news","statnews","reuters","bloomberg"]): return "news"
    return "blog"
def run(industry: str, seed_file: str, html_report: bool = False):
    cfg = yaml.safe_load(open(seed_file))
    sources = cfg.get("sources", []); now = datetime.now(timezone.utc)
    rows = []
    for s in sources:
        url = s["url"]; declared = s.get("type"); engagement = float(s.get("engagement", 0))
        html = fetch(url); text = extract_main_text(html); published = try_extract_date(html)
        comp = sentiment_score(text); s01 = scale_compound_to_0_100(comp)
        fresh = freshness_decay(published, now=now); stype = classify_source_type(url, declared)
        weight = doc_weight(stype, fresh, engagement)
        rows.append({"industry": industry, "url": url, "source_type": stype, "published": published.isoformat() if published else "",
                     "compound": comp, "score_0_100": s01, "freshness": fresh, "engagement": engagement, "weight": weight, "chars": len(text)})
    df = pd.DataFrame(rows); agg = aggregate_score(rows)
    ts = now.strftime("%Y%m%d_%H%M%S")
    df.to_csv(f"reports/{industry}_{ts}.csv", index=False)
    with open(f"reports/{industry}_{ts}.json", "w") as f: json.dump({"industry": industry, "generated_at": now.isoformat(), "documents": rows, "aggregate": agg}, f, indent=2)
    if html_report:
        with open(f"reports/{industry}_{ts}.html", "w") as f:
            f.write(render_html(industry, agg["score"], df))
    print(agg)
def render_html(industry: str, score: float, df):
    return f"<!doctype html><html><head><meta charset='utf-8'><title>{industry} Sentiment</title></head><body><h1>{industry} — Score: {score:.1f}/100</h1>{df.to_html(index=False)}</body></html>"
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--industry", required=True)
    ap.add_argument("--seed", required=True)
    ap.add_argument("--html", action="store_true")
    args = ap.parse_args()
    run(args.industry, args.seed, html_report=args.html)
if __name__ == "__main__": main()
