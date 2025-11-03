# sentimentanalysis

A free, working sentiment analyzer for PESTLE/THOR industry scoring. It scrapes seed URLs (news, blogs, forums, research), runs sentiment, and aggregates a 0–100 Industry Sentiment Score with source-type weighting and freshness decay.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m nltk.downloader vader_lexicon
PYTHONPATH=src python -m sentimentanalysis.cli --industry "Pharmaceuticals" --seed seeds/example_pharma.yml --html
```
