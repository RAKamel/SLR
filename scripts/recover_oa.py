r"""Recover EC6 reports through public OA sources, without changing review decisions.

PowerShell: py -3 -P 'scripts\recover_oa.py' [--limit N] [--ids R0035,R0170]
           py -3 -P 'scripts\recover_oa.py' --selftest

Only validated PDFs are saved, exclusively under data/fulltext/recovered/. Existing
recovered IDs are skipped. Logs contain the selected EC6 records; reruns on the
same date retain that day's other rows. Earlier logs preserve source provenance
for skipped IDs. The workbook and data/fulltext/<id>.pdf are never written.

Optional environment variables: UNPAYWALL_EMAIL, CORE_API_KEY. No credentials are
embedded in logs. Three retries means four total requests (backoff 1, 2, 4 s).
Title searches are bounded to 50 results and require an exact normalized match.
The optional pypdf parser is preferred; the byte-pattern fallback cannot count
compressed page objects, so installing pypdf can improve validation coverage.

API references:
https://docs.openalex.org/api-entities/works/get-a-single-work
https://unpaywall.org/products/api
https://info.arxiv.org/help/api/user-manual.html
https://api.semanticscholar.org/api-docs/graph
https://api.core.ac.uk/docs/v3
"""

import argparse
import csv
import io
import os
import re
import sys
import threading
import time
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import parse_qs, quote, unquote, urlencode, urljoin, urlsplit, urlunsplit

import requests
from openpyxl import load_workbook

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

ROOT = Path(__file__).resolve().parent.parent
WORKBOOK = ROOT / 'data' / 'extraction' / 'extraction_v2.xlsx'
EARLIER_PASS = ROOT / 'data' / 'screening' / 'fulltext_retrieval_2026-10-30.csv'
LOG_DIR = ROOT / 'data' / 'fulltext'
RECOVERED_DIR = LOG_DIR / 'recovered'
CSV_FIELDS = ('record_id', 'doi', 'source', 'url', 'status')
SOURCE_ORDER = ('OpenAlex', 'Unpaywall', 'arXiv', 'Semantic Scholar', 'CORE', 'publisher')
USER_AGENT = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
              'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36 '
              'systematic-review OA-recovery/1.0')
PAGE_OBJECT = re.compile(rb'/Type\s*/Page\b')  # \b excludes /Pages.
ARXIV_ID = re.compile(r'(?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?', re.I)
ATOM = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}


def normalise_title(value):
    text = unicodedata.normalize('NFKC', unescape(str(value or ''))).casefold()
    return ' '.join(''.join(c if c.isalnum() else ' ' for c in text).split())


def normalise_doi(value):
    text = unquote(str(value or '').strip())
    text = re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*)', '', text, flags=re.I)
    return text.strip().casefold()


def title_matches(left, right):
    return bool(normalise_title(left)) and normalise_title(left) == normalise_title(right)


def web_url(value):
    if not isinstance(value, str):
        return ''
    value = unescape(value.strip())
    try:
        parsed = urlsplit(value)
    except ValueError:
        return ''
    if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username:
        return ''
    return value


def unique_urls(values):
    seen = set()
    for value in values:
        url = web_url(value)
        if url and url not in seen:
            seen.add(url)
            yield url


@dataclass
class Record:
    record_id: str
    title: str
    doi: str = ''
    landing_pages: list = field(default_factory=list)


@dataclass
class Candidate:
    url: str
    body: bytes = None
    error: str = ''
    source: str = ''


class FetchError(Exception):
    def __init__(self, reason, url):
        super().__init__(reason)
        self.reason = reason
        self.url = url


def retry_after_seconds(value):
    try:
        return max(0.0, float(value))
    except (TypeError, ValueError):
        try:
            when = parsedate_to_datetime(value)
            if when.tzinfo is None:
                when = when.replace(tzinfo=timezone.utc)
            return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())
        except (TypeError, ValueError, OverflowError):
            return 0.0


class HostLimiter:
    """Serialize each host, including redirected requests, across all workers."""

    def __init__(self):
        self.guard = threading.Lock()
        self.hosts = {}

    def host(self, url):
        hostname = urlsplit(url).hostname or ''
        # Share one connection/rate budget across arXiv's API and PDF hosts.
        key = 'arxiv.org' if hostname.endswith('.arxiv.org') else hostname
        with self.guard:
            if key not in self.hosts:
                self.hosts[key] = [threading.Lock(), 0.0]
            return key, self.hosts[key]

    @staticmethod
    def interval(hostname):
        if hostname == 'arxiv.org':
            return 3.0
        if hostname == 'api.core.ac.uk':
            return 10.0
        return 1.0


class HttpClient:
    def __init__(self):
        self.limiter = HostLimiter()
        self.local = threading.local()

    def session(self):
        if not hasattr(self.local, 'session'):
            self.local.session = requests.Session()
            self.local.session.headers.update({'User-Agent': USER_AGENT})
        return self.local.session

    def get(self, url, params=None, headers=None):
        """Apply retries/rate limits to metadata, PDFs, and every redirect hop."""
        if not web_url(url):
            raise FetchError('invalid URL', str(url))
        current, current_params = url, params
        current_headers = dict(headers or {})
        for _ in range(11):
            hostname, state = self.limiter.host(current)
            response = None
            for attempt in range(4):
                with state[0]:
                    time.sleep(max(0.0, state[1] - time.monotonic()))
                    try:
                        response = self.session().get(
                            current, params=current_params, headers=current_headers,
                            timeout=(15, 60), allow_redirects=False,
                        )
                    except requests.RequestException as exc:
                        state[1] = time.monotonic() + max(
                            self.limiter.interval(hostname), 2 ** attempt if attempt < 3 else 0)
                        if attempt == 3:
                            raise FetchError(f'network {type(exc).__name__}', current) from None
                        continue
                    state[1] = time.monotonic() + self.limiter.interval(hostname)
                    retryable = response.status_code in (403, 429) or 500 <= response.status_code <= 599
                    if retryable:
                        state[1] = max(state[1], time.monotonic() + max(
                            2 ** attempt if attempt < 3 else 0,
                            retry_after_seconds(response.headers.get('Retry-After')),
                        ))
                    if retryable and attempt < 3:
                        response.close()
                        continue
                break
            if response.status_code in (301, 302, 303, 307, 308):
                target = urljoin(response.url, response.headers.get('Location', ''))
                response.close()
                if not web_url(target) or target == current:
                    raise FetchError('invalid redirect', current)
                if urlsplit(target).netloc != urlsplit(current).netloc:
                    current_headers = {}  # Never forward CORE credentials to another host.
                current, current_params = target, None
                continue
            if response.status_code != 200:
                status = response.status_code
                response.close()
                raise FetchError(f'http {status}', current)
            return response
        raise FetchError('too many redirects', current)

    def json(self, url, params=None, headers=None):
        response = self.get(url, params=params, headers=headers)
        try:
            return response.json()
        except ValueError:
            raise FetchError('invalid JSON', url) from None
        finally:
            response.close()


def validate_pdf(body, reader=PdfReader):
    """Return 'ok' only for %PDF data with at least three pages."""
    if not body.startswith(b'%PDF'):
        return 'not a pdf (html or sign-in page)'
    if reader is None:
        pages = len(PAGE_OBJECT.findall(body))
    else:
        try:
            pages = len(reader(io.BytesIO(body), strict=False).pages)
        except Exception as exc:
            return f'invalid pdf ({type(exc).__name__})'
    return 'ok' if pages > 2 else f'pdf has {pages} pages (need >2)'


def remember_landings(record, values):
    record.landing_pages = list(unique_urls([*record.landing_pages, *values]))


def openalex(record, client):
    base = 'https://api.openalex.org/works'
    if record.doi:
        works = [client.json(f'{base}/doi:{quote(record.doi, safe="/")}')]
    elif record.title:
        results = client.json(base, params={
            'search': f'"{normalise_title(record.title)}"', 'per-page': 50,
        }).get('results', [])
        works = [w for w in results if title_matches(record.title, w.get('title') or w.get('display_name'))]
    else:
        works = []
    for work in works:
        # List results can truncate locations; fetch the matched singleton as well.
        # Try its already returned locations first so a later API error cannot hide them.
        for full in (False, True) if not record.doi else (False,):
            if full:
                work_id = str(work.get('id', '')).rsplit('/', 1)[-1]
                if not re.fullmatch(r'W\d+', work_id):
                    continue
                try:
                    work = client.json(f'{base}/{work_id}')
                except FetchError as exc:
                    yield Candidate(exc.url, error=exc.reason)
                    continue
            locations = [work.get('best_oa_location') or {}, *(work.get('locations') or [])]
            remember_landings(record, [loc.get('landing_page_url') for loc in locations])
            for url in unique_urls(loc.get('pdf_url') for loc in locations):
                yield Candidate(url)


def unpaywall(record, client):
    email = os.getenv('UNPAYWALL_EMAIL', '').strip()
    if not email or not record.doi:
        return
    work = client.json(f'https://api.unpaywall.org/v2/{quote(record.doi, safe="/")}',
                       params={'email': email})
    locations = [work.get('best_oa_location') or {}, *(work.get('oa_locations') or [])]
    remember_landings(record, [loc.get('url_for_landing_page') for loc in locations])
    for url in unique_urls(loc.get('url_for_pdf') for loc in locations):
        yield Candidate(url)


def arxiv(record, client):
    arxiv_doi = record.doi.removeprefix('10.48550/arxiv.') if record.doi.startswith('10.48550/arxiv.') else ''
    if arxiv_doi and ARXIV_ID.fullmatch(arxiv_doi):
        params = {'id_list': arxiv_doi, 'max_results': 50}
    else:
        terms = []
        if record.title:
            terms.append(f'ti:"{normalise_title(record.title)}"')
        if record.doi:
            # DOI is returned in Atom metadata but is not a supported search field.
            terms.append(f'all:"{record.doi.replace(chr(34), " ")}"')
        if not terms:
            return
        params = {'search_query': ' OR '.join(terms), 'start': 0, 'max_results': 50}
    endpoint = 'https://export.arxiv.org/api/query'
    response = client.get(endpoint, params=params)
    try:
        feed = ET.fromstring(response.content)
    except ET.ParseError:
        raise FetchError('invalid arXiv XML', endpoint) from None
    finally:
        response.close()
    for entry in feed.findall('a:entry', ATOM):
        entry_id = entry.findtext('a:id', '', ATOM)
        if urlsplit(entry_id).path.startswith('/api/errors'):
            raise FetchError('arXiv API error', endpoint)
        identifier = urlsplit(entry_id).path.removeprefix('/abs/')
        if not ARXIV_ID.fullmatch(identifier):
            continue
        matched_doi = bool(record.doi) and normalise_doi(entry.findtext('arxiv:doi', '', ATOM)) == record.doi
        matched_id = bool(arxiv_doi) and re.sub(r'v\d+$', '', identifier).casefold() == re.sub(r'v\d+$', '', arxiv_doi)
        if matched_doi or matched_id or title_matches(record.title, entry.findtext('a:title', '', ATOM)):
            yield Candidate(f'https://arxiv.org/pdf/{identifier}')


def semantic_scholar(record, client):
    base = 'https://api.semanticscholar.org/graph/v1/paper'
    fields = 'title,externalIds,openAccessPdf,url'
    if record.doi:
        works = [client.json(f'{base}/DOI:{quote(record.doi, safe="/")}', params={'fields': fields})]
    elif record.title:
        results = client.json(f'{base}/search', params={
            'query': record.title, 'limit': 50, 'fields': fields,
        }).get('data', [])
        works = [w for w in results if title_matches(record.title, w.get('title'))]
    else:
        works = []
    for work in works:
        yield from (Candidate(url) for url in unique_urls([(work.get('openAccessPdf') or {}).get('url')]))


def core(record, client):
    key = os.getenv('CORE_API_KEY', '').strip()
    if not key:
        return
    term = record.doi or record.title
    if not term:
        return
    escaped = term.replace('\\', '\\\\').replace('"', '\\"')
    query = f'{"doi" if record.doi else "title"}:"{escaped}"'
    result = client.json('https://api.core.ac.uk/v3/search/works/',
                         params={'q': query, 'limit': 50}, headers={'Authorization': f'Bearer {key}'})
    for work in result.get('results', []):
        doi_matches = bool(record.doi) and normalise_doi(work.get('doi')) == record.doi
        if not doi_matches and not title_matches(record.title, work.get('title')):
            continue
        urls = [work.get('downloadUrl'), *(work.get('sourceFulltextUrls') or [])]
        for url in unique_urls(urls):
            yield Candidate(url)


def publisher_name(url):
    host = (urlsplit(url).hostname or '').casefold()
    for domain, name in (('usenix.org', 'USENIX'), ('ndss-symposium.org', 'NDSS'),
                         ('openreview.net', 'OpenReview'), ('aclanthology.org', 'ACL Anthology'),
                         ('mdpi.com', 'MDPI')):
        if host == domain or host.endswith('.' + domain):
            return name
    return ''


class PdfLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.metadata = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta' and (attrs.get('name') or attrs.get('property') or '').casefold() == 'citation_pdf_url':
            self.metadata.append(attrs.get('content', ''))
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])


def publisher_urls(url, html=''):
    """Only article-specific rules; do not crawl reference lists or search venues."""
    name = publisher_name(url)
    if not name:
        return
    parsed = urlsplit(url)
    clean = urlunsplit((parsed.scheme, parsed.netloc, parsed.path.rstrip('/'), '', ''))
    if parsed.path.casefold().endswith('.pdf') or (name == 'MDPI' and parsed.path.endswith('/pdf')):
        yield url
        return
    if name == 'OpenReview':
        identifier = parse_qs(parsed.query).get('id', [''])[0]
        if identifier and parsed.path in ('/forum', '/pdf'):
            yield 'https://openreview.net/pdf?' + urlencode({'id': identifier})
        return
    if name == 'ACL Anthology':
        article_id = parsed.path.strip('/')
        if re.fullmatch(r'(?:\d{4}\.[\w.-]+|[A-Z]\d{2}-\d{4})', article_id, re.I):
            yield clean + '.pdf'
        return
    if name == 'MDPI' and parsed.path.strip('/'):
        yield clean + '/pdf'
    parser = PdfLinks()
    parser.feed(html)
    for value in [*parser.metadata, *parser.links] if name in ('USENIX', 'NDSS') else parser.metadata:
        candidate = urljoin(url, value)
        path = urlsplit(candidate).path.casefold()
        if publisher_name(candidate) != name or not path.endswith('.pdf'):
            continue
        if any(word in path for word in ('slides', 'appendix', 'supplement', 'poster')):
            continue
        if name == 'USENIX' and '/system/files/' not in path:
            continue
        if name == 'NDSS' and '/wp-content/uploads/' not in path:
            continue
        yield candidate


def publisher(record, client):
    if record.doi.startswith('10.18653/v1/'):
        yield Candidate('https://aclanthology.org/' + quote(record.doi.split('/', 1)[1], safe='') + '.pdf',
                        source='publisher:ACL Anthology')
    seeds = list(record.landing_pages)
    if record.doi:
        seeds.append('https://doi.org/' + quote(record.doi, safe='/'))
    for seed in unique_urls(seeds):
        if not publisher_name(seed) and urlsplit(seed).hostname not in ('doi.org', 'dx.doi.org'):
            continue
        for url in unique_urls(publisher_urls(seed)):
            yield Candidate(url, source='publisher:' + publisher_name(url))
        if urlsplit(seed).path.casefold().endswith('.pdf'):
            continue
        try:
            response = client.get(seed)
        except FetchError as exc:
            yield Candidate(exc.url, error=exc.reason)
            # The article page can refuse automated access while its public PDF
            # remains available, especially at MDPI. Use the resolved URL's rule.
            for url in unique_urls(publisher_urls(exc.url)):
                yield Candidate(url, source='publisher:' + publisher_name(url))
            continue
        try:
            resolved = response.url
            name = publisher_name(resolved)
            if not name:
                continue
            if response.content.startswith(b'%PDF'):
                yield Candidate(resolved, body=response.content, source='publisher:' + name)
                continue
            for url in unique_urls(publisher_urls(resolved, response.content.decode('utf-8', errors='replace'))):
                yield Candidate(url, source='publisher:' + name)
        finally:
            response.close()


FETCHERS = dict(zip(SOURCE_ORDER, (openalex, unpaywall, arxiv, semantic_scholar, core, publisher)))


def make_row(record, source='', url='', status='no candidate'):
    return dict(zip(CSV_FIELDS, (record.record_id, record.doi, source, url, status)))


def recover(record, client, output_dir, previous=None, fetchers=None):
    destination = output_dir / f'{record.record_id}.pdf'
    if destination.is_file():
        prior = (previous or {}).get(record.record_id, {})
        return make_row(record, prior.get('source') or 'existing', prior.get('url', ''), 'ok (already)')
    result = make_row(record)
    seen = set()
    fetchers = FETCHERS if fetchers is None else fetchers
    for source in SOURCE_ORDER:
        fetcher = fetchers.get(source)
        if fetcher is None:
            continue
        try:
            for candidate in fetcher(record, client):
                name = candidate.source or source
                if candidate.error:
                    result = make_row(record, name, candidate.url, candidate.error)
                    continue
                url = web_url(candidate.url)
                if not url or url in seen:
                    continue
                seen.add(url)
                try:
                    if candidate.body is None:
                        response = client.get(url)
                        try:
                            body = response.content
                        finally:
                            response.close()
                    else:
                        body = candidate.body
                    status = validate_pdf(body)
                except FetchError as exc:
                    result = make_row(record, name, exc.url, exc.reason)
                    continue
                result = make_row(record, name, url, status)
                if status != 'ok':
                    continue
                # Exclusive creation protects a file created by another run. Invalid
                # responses never reach disk; remove a partial file if writing fails.
                output_dir.mkdir(parents=True, exist_ok=True)
                try:
                    handle = destination.open('xb')
                except FileExistsError:
                    return make_row(record, 'existing', '', 'ok (already)')
                try:
                    with handle:
                        handle.write(body)
                except BaseException:
                    destination.unlink(missing_ok=True)
                    raise
                return result
        except FetchError as exc:
            result = make_row(record, source, exc.url, exc.reason)
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            # A changed metadata schema must not prevent trying the next source.
            result = make_row(record, source, '', f'metadata {type(exc).__name__}')
    return result


def read_csv(path):
    with path.open('r', encoding='utf-8', newline='') as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [name.lstrip('\ufeff') for name in (reader.fieldnames or [])]
        return list(reader)


def load_records(workbook=WORKBOOK, earlier_pass=EARLIER_PASS):
    landings = {}
    if earlier_pass.is_file():
        for row in read_csv(earlier_pass):
            landings[row.get('id')] = list(unique_urls([row.get('landing_page'), row.get('oa_url')]))
    book = load_workbook(workbook, read_only=True, data_only=True)
    try:
        rows = book['fulltext_qa'].iter_rows(values_only=True)
        headers = [str(value or '').strip() for value in next(rows)]
        if not {'id', 'title', 'doi', 'ft_ec_code'} <= set(headers):
            raise ValueError('fulltext_qa is missing required columns')
        records, seen = [], set()
        for cells in rows:
            row = dict(zip(headers, cells))
            if str(row.get('ft_ec_code') or '').strip() != 'EC6':
                continue
            record_id = str(row.get('id') or '').strip()
            if not re.fullmatch(r'R\d+', record_id) or record_id in seen:
                raise ValueError(f'invalid or duplicate EC6 id: {record_id!r}')
            seen.add(record_id)
            records.append(Record(record_id, str(row.get('title') or '').strip(),
                                  normalise_doi(row.get('doi')), landings.get(record_id, [])))
        return records
    finally:
        book.close()


def load_rescreen(csv_path=ROOT / 'data' / 'screening' / 'rescreen_v2_to_fulltext.csv',
                  corpus=ROOT / 'data' / 'screening' / 'corpus.xlsx'):
    """T1.4 overturns: records the author sent to full text after the AI excluded them."""
    wanted = [row['id'] for row in read_csv(csv_path)]
    book = load_workbook(corpus, read_only=True, data_only=True)
    try:
        rows = book['corpus'].iter_rows(values_only=True)
        head = [str(v or '').strip() for v in next(rows)]
        by_id = {r['id']: r for r in (dict(zip(head, c)) for c in rows) if r.get('id')}
    finally:
        book.close()
    if missing := [i for i in wanted if i not in by_id]:
        raise ValueError(f'not in corpus: {missing}')
    return [Record(i, str(by_id[i]['title'] or '').strip(), normalise_doi(by_id[i]['doi']), []) for i in wanted]


def previous_results(log_dir):
    results = {}
    for path in sorted(log_dir.glob('oa_recovery_????-??-??.csv')):
        for row in read_csv(path):
            if row.get('record_id') and row.get('status', '').startswith('ok'):
                results[row['record_id']] = row
    return results


def write_log(path, rows):
    # Retain earlier subsets from this date instead of losing them on a smoke run.
    merged = {row['record_id']: row for row in read_csv(path)} if path.is_file() else {}
    merged.update({row['record_id']: row for row in rows})
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f'.{path.name}.{os.getpid()}.tmp')
    try:
        with temporary.open('x', encoding='utf-8', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(merged.values())
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def fake_pdf(page_count):
    """Tiny synthetic PDF with an actual page tree/xref, usable with either validator."""
    kids = ' '.join(f'{i + 3} 0 R' for i in range(page_count))
    objects = ['<< /Type /Catalog /Pages 2 0 R >>',
               f'<< /Type /Pages /Count {page_count} /Kids [{kids}] >>']
    objects += ['<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] >>'] * page_count
    body, offsets = bytearray(b'%PDF-1.4\n'), [0]
    for number, content in enumerate(objects, 1):
        offsets.append(len(body))
        body.extend(f'{number} 0 obj\n{content}\nendobj\n'.encode('utf-8'))
    xref = len(body)
    body.extend(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode('utf-8'))
    for offset in offsets[1:]:
        body.extend(f'{offset:010d} 00000 n \n'.encode('utf-8'))
    body.extend((f'trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\n'
                 f'startxref\n{xref}\n%%EOF\n').encode('utf-8'))
    return bytes(body)


def selftest():
    from unittest.mock import patch

    assert normalise_title('  CYBENCH:\tA Framework!\n') == 'cybench a framework'
    assert title_matches('PenTestGPT:  A Study', 'pentestgpt — a\nstudy')
    assert title_matches('Ｆｕｌｌ Width &amp; Case', 'full width CASE')
    assert not title_matches('', '') and not title_matches('A study', 'A different study')
    assert normalise_doi('HTTPS://doi.org/10.9999/ABC') == '10.9999/abc'
    assert list(unique_urls(['https://[broken', 'https://example.org/ok', 'https://example.org/ok'])) == [
        'https://example.org/ok']
    for reader in (None, PdfReader):
        assert validate_pdf(fake_pdf(3), reader) == 'ok'
        assert validate_pdf(b'<html>sign in</html>', reader).startswith('not a pdf')
        assert validate_pdf(fake_pdf(1), reader) == 'pdf has 1 pages (need >2)'
        assert validate_pdf(fake_pdf(2), reader) != 'ok'  # /Pages must not count.
    assert retry_after_seconds('7') == 7 and retry_after_seconds('nonsense') == 0
    assert retry_after_seconds('Thu, 01 Jan 1970 00:00:00 GMT') == 0
    assert list(publisher_urls('https://openreview.net/forum?id=abc')) == ['https://openreview.net/pdf?id=abc']
    assert list(publisher_urls('https://aclanthology.org/2024.acl-long.1/')) == [
        'https://aclanthology.org/2024.acl-long.1.pdf']
    assert list(publisher_urls('https://www.mdpi.com/1234-5678/1/2/3')) == [
        'https://www.mdpi.com/1234-5678/1/2/3/pdf']
    assert publisher_name('https://usenix.org.evil.example/paper.pdf') == ''
    html = ('<a href="/system/files/paper-slides.pdf">slides</a>'
            '<meta content="/system/files/paper.pdf" name="citation_pdf_url">')
    assert list(publisher_urls('https://www.usenix.org/conference/test/presentation/a', html)) == [
        'https://www.usenix.org/system/files/paper.pdf']
    assert list(publisher_urls('https://www.ndss-symposium.org/paper/example/',
                               '<a href="/wp-content/uploads/paper.pdf">Paper</a>')) == [
        'https://www.ndss-symposium.org/wp-content/uploads/paper.pdf']

    class Response:
        def __init__(self, url, status=200, body=b'', headers=None):
            self.url, self.status_code, self.content = url, status, body
            self.headers = headers or {}
            self.closed = False

        def close(self):
            self.closed = True

    class Session:
        def __init__(self, responses):
            self.responses, self.calls = iter(responses), []

        def get(self, url, **kwargs):
            self.calls.append((url, kwargs))
            response = next(self.responses)
            if isinstance(response, Exception):
                raise response
            return response

    # Exercise real retry/redirect code using a virtual clock and fake HTTP only.
    tick, sleeps = [0.0], []

    def fake_sleep(seconds):
        sleeps.append(seconds)
        tick[0] += seconds

    with patch.object(time, 'monotonic', side_effect=lambda: tick[0]), patch.object(time, 'sleep', side_effect=fake_sleep):
        url = 'https://example.org/paper.pdf'
        responses = [Response(url, 403, headers={'Retry-After': '5'}), Response(url, 429),
                     Response(url, 503), Response(url)]
        http = HttpClient()
        http.local.session = Session(responses)
        assert http.get(url) is responses[-1]
        assert sleeps == [0.0, 5.0, 2.0, 4.0] and all(r.closed for r in responses[:-1])
        sleeps.clear()
        http = HttpClient()
        http.local.session = Session([Response(url, 403) for _ in range(4)])
        try:
            http.get(url)
            assert False, 'four failed requests must fail'
        except FetchError as exc:
            assert exc.reason == 'http 403'
        assert len(http.local.session.calls) == 4 and sleeps == [0.0, 1.0, 2.0, 4.0]
        http = HttpClient()
        http.local.session = Session([requests.ConnectionError(), Response(url)])
        assert http.get(url).status_code == 200 and len(http.local.session.calls) == 2
        http = HttpClient()
        http.local.session = Session([
            Response('https://api.core.ac.uk/start', 302, headers={'Location': url}), Response(url),
        ])
        assert http.get('https://api.core.ac.uk/start', params={'q': 'test'},
                        headers={'Authorization': 'Bearer offline-test'}).url == url
        assert http.local.session.calls[1][1]['headers'] == {}
        assert http.local.session.calls[1][1]['params'] is None

    class MetadataClient:
        def __init__(self, data, xml=b''):
            self.data, self.xml, self.calls = data, xml, []

        def json(self, url, **kwargs):
            self.calls.append((url, kwargs))
            return self.data

        def get(self, url, **kwargs):
            self.calls.append((url, kwargs))
            return Response(url, body=self.xml)

    # Search results with a similar title must never become recovery candidates.
    wanted = Record('R0099', 'Exact: A Study')
    client = MetadataClient({'results': [
        {'title': 'A different study', 'best_oa_location': {'pdf_url': 'https://example.org/wrong.pdf'}},
        {'title': 'EXACT — A Study', 'best_oa_location': {'pdf_url': 'https://example.org/best.pdf'},
         'locations': [{'pdf_url': 'https://example.org/best.pdf'}, {'pdf_url': 'https://example.org/alternate.pdf'}]},
    ]})
    assert [c.url for c in openalex(wanted, client)] == [
        'https://example.org/best.pdf', 'https://example.org/alternate.pdf']
    client = MetadataClient({'data': [
        {'title': 'Unrelated', 'openAccessPdf': {'url': 'https://example.org/wrong.pdf'}},
        {'title': 'Exact a study', 'openAccessPdf': {'url': 'https://example.org/right.pdf'}},
    ]})
    assert [c.url for c in semantic_scholar(wanted, client)] == ['https://example.org/right.pdf']
    xml = (b'<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">'
           b'<entry><id>http://arxiv.org/abs/2401.00001v2</id><title>Exact A Study</title></entry>'
           b'<entry><id>http://arxiv.org/abs/2401.00002</id><title>Wrong title</title>'
           b'<arxiv:doi>10.9999/test</arxiv:doi></entry>'
           b'<entry><id>http://arxiv.org/abs/2401.00003</id><title>Unrelated</title></entry></feed>')
    client = MetadataClient({}, xml)
    assert [c.url for c in arxiv(wanted, client)] == ['https://arxiv.org/pdf/2401.00001v2']
    assert [c.url for c in arxiv(Record('R0098', 'No title match', '10.9999/test'), client)] == [
        'https://arxiv.org/pdf/2401.00002']
    with patch.dict(os.environ, {'CORE_API_KEY': 'offline-test', 'UNPAYWALL_EMAIL': 'offline@example.org'}):
        client = MetadataClient({'results': [
            {'title': 'Unrelated', 'downloadUrl': 'https://example.org/wrong.pdf'},
            {'title': 'Exact A Study', 'downloadUrl': 'https://example.org/right.pdf'},
        ]})
        assert [c.url for c in core(wanted, client)] == ['https://example.org/right.pdf']
        assert client.calls[0][1]['headers'] == {'Authorization': 'Bearer offline-test'}
        client = MetadataClient({'best_oa_location': {'url_for_pdf': 'https://example.org/right.pdf'},
                                 'oa_locations': [{'url_for_pdf': 'https://example.org/alternate.pdf'}]})
        assert [c.url for c in unpaywall(Record('R0098', 'Study', '10.9999/test'), client)] == [
            'https://example.org/right.pdf', 'https://example.org/alternate.pdf']
    with patch.dict(os.environ, {'CORE_API_KEY': '', 'UNPAYWALL_EMAIL': ''}):
        assert list(core(wanted, None)) == [] and list(unpaywall(wanted, None)) == []

    class OfflineClient:
        def get(self, *args, **kwargs):
            raise AssertionError('selftest attempted network access')

    calls = []

    def stub(name, body=None, error=''):
        def fetcher(record, client):
            calls.append(name)
            if error:
                raise FetchError(error, f'https://example.org/{name}')
            if body is not None:
                yield Candidate(f'https://example.org/{name}.pdf', body=body)
        return fetcher

    with TemporaryDirectory(prefix='recover_oa_selftest_') as temporary:
        out = Path(temporary) / 'recovered'
        client = OfflineClient()
        fetchers = {name: stub(name, fake_pdf(3)) for name in SOURCE_ORDER}
        first = Record('R0001', 'Example')
        result = recover(first, client, out, fetchers=fetchers)
        assert calls == ['OpenAlex'] and result['source'] == 'OpenAlex' and result['status'] == 'ok'
        assert tuple(result) == CSV_FIELDS and (out / 'R0001.pdf').read_bytes() == fake_pdf(3)
        calls.clear()
        fetchers['OpenAlex'] = stub('OpenAlex', error='http 403')
        fetchers['Unpaywall'] = stub('Unpaywall', b'<html>login</html>')
        result2 = recover(Record('R0002', 'Example'), client, out, fetchers=fetchers)
        assert calls == list(SOURCE_ORDER[:3]) and result2['source'] == 'arXiv' and result2['status'] == 'ok'
        calls.clear()
        already = recover(first, client, out, {'R0001': result}, fetchers)
        assert calls == [] and already['status'] == 'ok (already)' and already['source'] == 'OpenAlex'
        fetchers = {name: stub(name) for name in SOURCE_ORDER}
        missing = recover(Record('R0003', 'Example'), client, out, fetchers=fetchers)
        assert calls == list(SOURCE_ORDER) and missing['status'] == 'no candidate'
        calls.clear()
        fetchers['OpenAlex'] = stub('OpenAlex', fake_pdf(1))
        fetchers['publisher'] = stub('publisher', error='http 404')
        failure = recover(Record('R0004', 'Example'), client, out, fetchers=fetchers)
        assert failure['source'] == 'publisher' and failure['status'] == 'http 404'
        assert not (out / 'R0004.pdf').exists()
        log = Path(temporary) / 'oa_recovery_2000-01-01.csv'
        write_log(log, [result, missing])
        write_log(log, [already])
        rows = read_csv(log)
        assert len(rows) == 2 and rows[0] == already and tuple(rows[0]) == CSV_FIELDS
        assert previous_results(log.parent)['R0001']['source'] == 'OpenAlex'
    print('selftest ok')


def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--limit', type=int, help='process at most N selected EC6 records')
    parser.add_argument('--ids', help='comma-separated EC6 IDs')
    parser.add_argument('--selftest', action='store_true', help='run deterministic offline assertions')
    parser.add_argument('--rescreen', action='store_true', help='recover the T1.4 overturns (rescreen_v2_to_fulltext.csv) instead of EC6')
    args = parser.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if args.limit is not None and args.limit < 0:
        parser.error('--limit must be nonnegative')
    records = load_rescreen() if args.rescreen else load_records()
    if args.ids is not None:
        selected = {value.strip() for value in args.ids.split(',') if value.strip()}
        unknown = selected - {r.record_id for r in records}
        if not selected or unknown:
            parser.error('--ids must name EC6 records; unknown: ' + ', '.join(sorted(unknown)))
        records = [r for r in records if r.record_id in selected]
    if args.limit is not None:
        records = records[:args.limit]
    for name, variable in (('Unpaywall', 'UNPAYWALL_EMAIL'), ('CORE', 'CORE_API_KEY')):
        if not os.getenv(variable, '').strip():
            print(f'{name}: skipped ({variable} unset)')
    print(f'Selected {len(records)} EC6 records; PDF validator: {"pypdf" if PdfReader else "page-object count"}')
    client, previous = HttpClient(), previous_results(LOG_DIR)
    with ThreadPoolExecutor(max_workers=4) as executor:
        rows = list(executor.map(lambda record: recover(record, client, RECOVERED_DIR, previous), records))
    output = LOG_DIR / f'oa_recovery_{"rescreen_" if args.rescreen else ""}{date.today().isoformat()}.csv'
    write_log(output, rows)
    for row in rows:
        print(f'{row["record_id"]}: {row["source"] or "none"} | {row["status"]}')
    print('By source:', dict(sorted(Counter(r['source'] or 'none' for r in rows).items())))
    print('By status:', dict(sorted(Counter(r['status'] for r in rows).items())))
    print(f'written: {output}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
