#!/usr/bin/env python3
"""Validate generated SEO, local links, resources and basic HTML accessibility."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import json
import re
import xml.etree.ElementTree as ET
from build_seo import BASE, ROOT, Metadata, build, canonical, indexable, public_pages

class Document(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.tags = []
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def check():
    build(check=True)
    pages = {p: p.read_text(encoding='utf-8') for p in public_pages()}
    docs = {p: Document(s) for p, s in pages.items()}
    errors = []
    def require(condition, message):
        if not condition:
            errors.append(message)
    titles, descriptions = [], []
    for path, source in pages.items():
        name = path.relative_to(ROOT).as_posix()
        doc, meta, url = docs[path], Metadata(source), canonical(path)
        titles.append(meta.title)
        descriptions.append(meta.meta['description'])
        canonicals = [a.get('href') for t, a in doc.tags if t == 'link' and a.get('rel') == 'canonical']
        require(canonicals == [url], f'{name}: canonical mismatch')
        for field, value in [('og:url', url), ('og:title', meta.title), ('twitter:title', meta.title),
                             ('og:description', meta.meta['description']), ('twitter:description', meta.meta['description'])]:
            require(meta.meta.get(field) == value, f'{name}: {field} mismatch')
        jsonld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)
        require(len(jsonld) == 1, f'{name}: expected one JSON-LD graph')
        try:
            graph = json.loads(jsonld[0])
            require(graph['@context'] == 'https://schema.org', f'{name}: invalid context')
            nodes = {n['@id']: n for n in graph['@graph']}
            person = nodes[BASE + '#person']
            require(person['@type'] == 'Person' and person['name'] == 'Pritam Bandgar', f'{name}: identity mismatch')
            require(person['sameAs'] == ['https://www.linkedin.com/in/pritam8/', 'https://github.com/Preetbandgar'], f'{name}: profile mismatch')
            require(nodes[BASE + '#website']['@type'] == 'WebSite', f'{name}: missing WebSite')
            require(nodes[url + '#webpage']['url'] == url, f'{name}: page URL mismatch')
            if url == BASE:
                require(nodes[url + '#webpage']['@type'] == 'ProfilePage', 'Missing homepage ProfilePage')
                require(nodes[url + '#webpage']['mainEntity']['@id'] == person['@id'], 'Invalid mainEntity')
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            errors.append(f'{name}: invalid JSON-LD: {exc}')
        require(sum(t == 'h1' for t, _ in doc.tags) == 1, f'{name}: expected one h1')
        require(any(t == 'html' and a.get('lang') == 'en' for t, a in doc.tags), f'{name}: missing language')
        require('width=device-width' in meta.meta.get('viewport', ''), f'{name}: missing mobile viewport')
        ids = [a['id'] for _, a in doc.tags if 'id' in a]
        require(len(ids) == len(set(ids)), f'{name}: duplicate IDs')
        for tag, attrs in doc.tags:
            if tag == 'img':
                require('alt' in attrs, f'{name}: missing image alt')
            for attr in ('href', 'src', 'poster', 'data'):
                raw = attrs.get(attr, '')
                target = urlsplit(urljoin(BASE + name, raw))
                if not raw or target.scheme not in ('http', 'https') or target.netloc != urlsplit(BASE).netloc:
                    continue
                rel = unquote(target.path).lstrip('/') or 'index.html'
                if rel.endswith('/'):
                    rel += 'index.html'
                dest = ROOT / rel
                require(dest.is_file(), f'{name}: missing local resource {raw}')
                if target.fragment and dest in docs:
                    require(target.fragment in {a.get('id') for _, a in docs[dest].tags}, f'{name}: missing fragment {raw}')
    for label, values in [('title', titles), ('description', descriptions)]:
        require(all(count == 1 for count in Counter(values).values()), f'Duplicate {label}')
    locs = [el.text for el in ET.parse(ROOT / 'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    require(locs == sorted(canonical(p) for p, s in pages.items() if indexable(s)), 'Sitemap coverage mismatch')
    require((ROOT / 'google9c7008279423db5a.html').read_text().strip() == 'google-site-verification: google9c7008279423db5a.html', 'Google verification changed')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(pages)} pages; canonical/social metadata, JSON-LD, sitemap coverage, unique titles/descriptions, local links/resources/fragments, language, viewport, headings, image alt and verification.')

if __name__ == '__main__':
    check()
