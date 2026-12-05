# Version candidates for the not_retrieved records (2026-12-05)

Records examined: 252 (stage = not_retrieved in record_status.csv). Candidate rows: 127. DAI704 PDFs found under the project folder (recursive, read-only): 315.

## Candidate rows per source and confidence

| source | high | medium | low | total | records with >=1 row |
|---|---|---|---|---|---|
| local | 0 | 0 | 0 | 0 | 0 |
| arxiv | 1 | 0 | 18 | 19 | 19 |
| openalex | 35 | 1 | 0 | 36 | 32 |
| s2 | 21 | 1 | 49 | 71 | 70 |
| dai704 | 1 | 0 | 0 | 1 | 1 |

OpenAlex rows: 35 at locations flagged open access, 1 at locations not flagged open access (publisher copies; kept in the CSV, not counted as open anywhere below).

## Partition of the records (mutually exclusive, sums to the total)

- A. At least one high-confidence OPEN version (local, arxiv, s2, or an OpenAlex location flagged open access): 30
- B. Not A, but a medium/high-confidence DAI704 PDF: 0
- C. Neither (need library access or an author request): 222
- Check: A + B + C = 252 of 252

Version type of the high-confidence open rows (records with >=1 row of that type; a record can appear in several): published=16, accepted=2, preprint=16, unknown=18
A records with a preprint/accepted-type row but no published-type open row: 14
A records whose only high-confidence open rows are version_type unknown: 0

High-confidence records per source (not exclusive): local=0, arxiv=1, openalex=30, s2=20, dai704=1
Records with a low- or medium-only open row that did not reach A (not counted anywhere above): 1

## Lookup failures (rate limits / network)

- arxiv: lookups that gave up for 18 records; of these, in bucket C: 17
- openalex: lookups that gave up for 0 records; of these, in bucket C: 0
- s2: lookups that gave up for 49 records; of these, in bucket C: 41
- Bucket C records with at least one failed lookup (their 'nothing' is unknown rather than none): 53 of 222

## Network log

- arxiv HTTP 429: 96
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22adaptive+retrieval+agents+for+factu: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22agentic+rag+for+command+generation+: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22ai+as+a+tool+for+cyber+attacks%22&m: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22ai+driven+penetration+testing+a+sur: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22automating+cyber+threat+intelligenc: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22autonomous+detection+engineering+fr: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22clouseau+a+hierarchical+multi+agent: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22debatecti+enhancing+att+ck+techniqu: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22design+and+implementation+of+a+mult: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22enhancing+software+vulnerability+an: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22key+technologies+for+low+altitude+i: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22multi+agent+phishing+detection+and+: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22protocolfuzz+agents+multi+agent+sem: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22ptfusion+llm+driven+context+aware+k: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3A%22thaiti+verifiable+synthesis+of+wazu: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aadaptive+AND+ti%3Aretrieval+AND+ti%3Aa: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aagentic+AND+ti%3Acommand+AND+ti%3Agene: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aanalysis+AND+ti%3Arecent+AND+ti%3Abase: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aautomating+AND+ti%3Acyber+AND+ti%3Athr: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aautonomous+AND+ti%3Adetection+AND+ti%3: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Abased+AND+ti%3Aasynchronous+AND+ti%3Aa: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Adebatecti+AND+ti%3Aenhancing+AND+ti%3A: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Adriven+AND+ti%3Apenetration+AND+ti%3At: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aenhancing+AND+ti%3Anetwork+AND+ti%3Are: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aenhancing+AND+ti%3Asoftware+AND+ti%3Av: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Amulti+AND+ti%3Aagent+AND+ti%3Aphishing: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aprotocolfuzz+AND+ti%3Aagents+AND+ti%3A: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Aptfusion+AND+ti%3Adriven+AND+ti%3Acont: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Atechnologies+AND+ti%3Aaltitude+AND+ti%: 1
- arxiv gave up http://export.arxiv.org/api/query?search_query=ti%3Athaiti+AND+ti%3Averifiable+AND+ti%3Asy: 1
- s2 HTTP 429: 4
- s2 gave up https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,year,authors,externalIds: 1

Scoring: title_sim = difflib ratio on accent-stripped, punctuation-stripped lower-case titles; high = sim >= 0.95 and first-author surname match; medium = sim >= 0.85, or sim >= 0.70 with author match; otherwise low. By-DOI OpenAlex/S2 rows compare the record title with the database's own title for that DOI, so 'high' there means the DOI resolved to the same work, not that a usable copy was checked. Local and dai704 rows use the extracted text where a .txt exists (see note).
