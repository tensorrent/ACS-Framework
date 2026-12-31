#!/usr/bin/env python3
"""Assemble the static documentary site under build/site and check it offline.

The site is plain HTML, CSS and ES modules from site/, with three.js and KaTeX vendored in
site/vendor (checked against site/vendor/VENDOR.sha256). Papers are served beside it so the
site links straight to each PDF and its LaTeX source. Rendered assets are listed in
site/assets/manifest.json with their generator and sha256, so a regenerated asset that drifts
fails the build instead of shipping silently. Nothing here touches the network.

Each page's canonical link, social tags and structured data, plus robots.txt and sitemap.xml, are
written at build time from site_config.SITE_URL, so moving the site is a one-line change.
"""
import argparse
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import quote, unquote, urlsplit

from site_config import SITE_URL

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
# Development-only parts of site/ that are never published.
SKIP = {'blender', 'tests', 'node_modules', 'package.json', 'package-lock.json'}
REF = re.compile(r'''(?<![\w-])(?:href|src)\s*=\s*["']([^"']+)["']''', re.I)
DATA_KEYS = {'pdf', 'tex', 'source', 'path', 'figure', 'output'}
ID = re.compile(r'''(?<![\w-])id\s*=\s*["']([^"']+)["']''', re.I)
SCRIPT = re.compile(r'<script\b.*?</script>', re.I | re.S)
IMG = re.compile(r'<img\b[^>]*>', re.I)
CDN_THREE = 'https://unpkg.com/three@0.128.0/'
VENDORED_THREE = {'build/three.module.js': '../vendor/three/three.module.js',
                  'examples/jsm/': '../vendor/three/addons/'}
HOME_MARK = '<span data-site-home>ACS Framework</span>'
HOME_LINK = '<a href="../index.html" style="color:inherit;text-decoration:underline">ACS Framework</a>'


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_vendor():
    problems = []
    listing = SITE / 'vendor' / 'VENDOR.sha256'
    for line in listing.read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        path = SITE / 'vendor' / name
        if not path.exists():
            problems.append(f'vendor file missing: {name}')
        elif sha256(path) != digest:
            problems.append(f'vendor file changed: {name}')
    return problems


def check_manifest():
    """Every rendered asset must exist, match its recorded hash, and name its generator."""
    manifest = SITE / 'assets' / 'manifest.json'
    if not manifest.exists():
        return [], []
    entries = json.loads(manifest.read_text())['assets']
    problems = []
    for entry in entries:
        path = SITE / 'assets' / entry['output']
        generator = SITE / entry['generator']
        if not generator.exists():
            problems.append(f"{entry['id']}: generator {entry['generator']} missing")
        if not path.exists():
            problems.append(f"{entry['id']}: {entry['output']} missing")
        elif sha256(path) != entry['sha256']:
            problems.append(f"{entry['id']}: {entry['output']} does not match its recorded sha256")
    return problems, entries


def copy_tree(output):
    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(SITE, output, ignore=lambda d, names: [n for n in names if Path(d) == SITE and n in SKIP])
    for pattern in ('**/*.pdf', '**/*.tex'):
        for path in sorted((ROOT / 'papers').glob(pattern)):
            target = output / path.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    shutil.copy2(ROOT / 'papers' / 'catalog.json', output / 'data' / 'catalog.json')
    for path in sorted((ROOT / 'visualizations').glob('*.html')):
        target = output / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        # The published copy loads the vendored three.js, never a CDN, and links back to the site.
        page = path.read_text(encoding='utf-8')
        for cdn, local in VENDORED_THREE.items():
            page = page.replace(CDN_THREE + cdn, local)
        target.write_text(page.replace(HOME_MARK, HOME_LINK), encoding='utf-8')


def html_pages(output):
    return sorted(output.rglob('*.html'))


def page_url(rel):
    """Public address of a built file: directory indexes are published without index.html."""
    rel = rel.as_posix()
    return f"{SITE_URL}/{quote(rel.removesuffix('index.html') if rel.split('/')[-1] == 'index.html' else rel)}"


def head_field(page, pattern):
    match = re.search(pattern, page, re.I | re.S)
    return html.unescape(re.sub(r'\s+', ' ', match[1]).strip()) if match else ''


def add_head_tags(output):
    """Write canonical, social and structured-data tags into every page that can be indexed."""
    author = {'@type': 'Person', 'name': 'Bradley Wallace'}
    for path in html_pages(output):
        page = path.read_text(encoding='utf-8')
        rel = path.relative_to(output)
        depth = '../' * (len(rel.parts) - 1)
        if rel.name == '404.html':
            # Served at any depth, so its links have to be absolute paths.
            page = page.replace('{{SITE_PATH}}', urlsplit(SITE_URL).path.rstrip('/'))
            path.write_text(page, encoding='utf-8')
            continue
        url = page_url(rel)
        title = head_field(page, r'<title>(.*?)</title>')
        description = head_field(page, r'<meta name="description" content="([^"]*)"')
        date = head_field(page, r'<time datetime="(\d{4}-\d\d-\d\d)')
        data = {'@context': 'https://schema.org', 'url': url, 'description': description, 'inLanguage': 'en',
                'author': author}
        if rel.as_posix() == 'index.html':
            data |= {'@type': 'WebSite', 'name': 'ACS Framework'}
        elif rel.parts[0] == 'visualizations':
            data |= {'@type': 'WebPage', 'name': title}
        else:
            data |= {'@type': 'Article', 'headline': re.split(r' [|·] ACS Framework$', title)[0]} | ({'datePublished': date} if date else {})
        e = lambda value: html.escape(value, quote=True)
        # "<" is escaped so no text can close the script element early.
        payload = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
        tags = '\n'.join([
            f'<link rel="canonical" href="{e(url)}">',
            f'<link rel="icon" href="{depth}favicon.svg" type="image/svg+xml">',
            '<meta property="og:site_name" content="ACS Framework">',
            f'<meta property="og:type" content="{"website" if data["@type"] != "Article" else "article"}">',
            f'<meta property="og:title" content="{e(title)}">',
            f'<meta property="og:description" content="{e(description)}">',
            f'<meta property="og:url" content="{e(url)}">',
            f'<meta property="og:image" content="{SITE_URL}/assets/social-card.png">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            '<meta property="og:image:alt" content="ACS Framework, by Bradley Wallace">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<script type="application/ld+json">{payload}</script>',
        ])
        path.write_text(page.replace('</head>', tags + '\n</head>', 1), encoding='utf-8')


def write_crawler_files(output):
    """robots.txt and a sitemap of the pages and the catalogue's PDFs."""
    urls = [page_url(p.relative_to(output)) for p in html_pages(output) if p.name != '404.html']
    catalog = json.loads((output / 'data' / 'catalog.json').read_text())['papers']
    urls += [f"{SITE_URL}/{quote(entry['pdf'])}" for entry in catalog]
    urls += [f'{SITE_URL}/{quote(p.relative_to(output).as_posix())}'
             for folder in ('disclosures', 'research') for p in sorted((output / folder).rglob('*.pdf'))]
    rows = ''.join(f'  <url><loc>{html.escape(url)}</loc></url>\n' for url in urls)
    (output / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n')
    (output / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')


def data_paths(node):
    """Yield repo-relative paths named by the site's data files (papers, figures, assets)."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key in DATA_KEYS and isinstance(value, str) and not re.match(r'[a-z]+:', value):
                yield value
            else:
                yield from data_paths(value)
    elif isinstance(node, list):
        for value in node:
            yield from data_paths(value)


def exists_exact(path, root):
    """True if path exists under root with this exact letter case (macOS is lenient, Pages is not)."""
    if not path.exists() or not path.is_relative_to(root):
        return False
    while path != root:
        if path.name not in {p.name for p in path.parent.iterdir()}:
            return False
        path = path.parent
    return True


def check_links(output):
    problems, external = [], 0
    output = output.resolve()
    pages = {path: path.read_text(encoding='utf-8') for path in html_pages(output)}
    # Script bodies build links from data, which is checked below; keep only the script tags.
    markup = {path: SCRIPT.sub(lambda m: m[0][:m[0].index('>') + 1], page) for path, page in pages.items()}
    ids = {path: set(ID.findall(page)) for path, page in markup.items()}
    base = urlsplit(SITE_URL)
    for page, text in markup.items():
        name = page.relative_to(output)
        for ref in REF.findall(text):
            ref = html.unescape(ref)
            parts = urlsplit(ref)
            if ref.startswith(SITE_URL + '/'):
                target = output / unquote(parts.path.removeprefix(base.path).lstrip('/'))
            elif parts.scheme or ref.startswith('//'):
                external += 1
                continue
            elif parts.path.startswith('/'):
                target = output / unquote(parts.path.removeprefix(base.path).lstrip('/'))
            else:
                target = (page.parent / unquote(parts.path)).resolve() if parts.path else page
            if target.is_dir():
                target /= 'index.html'
            if not exists_exact(target, output):
                problems.append(f'{name}: broken link {ref}')
            elif parts.fragment and target in ids and unquote(parts.fragment) not in ids[target]:
                problems.append(f'{name}: no such section {ref}')
    for data in sorted((output / 'data').glob('*.json')):
        for ref in data_paths(json.loads(data.read_text())):
            if not exists_exact(output / ref, output):
                problems.append(f'{data.relative_to(output)}: missing target {ref}')
    return problems, external


def check_pages(output):
    """Titles, descriptions, unique ids, image text, and no code or styles fetched from elsewhere."""
    problems, titles = [], Counter()
    for path in html_pages(output):
        page = path.read_text(encoding='utf-8')
        name = path.relative_to(output)
        title = head_field(page, r'<title>(.*?)</title>')
        titles[title] += 1
        if not title:
            problems.append(f'{name}: no title')
        if name.name != '404.html' and not head_field(page, r'<meta name="description" content="([^"]*)"'):
            problems.append(f'{name}: no description')
        for value, count in Counter(ID.findall(SCRIPT.sub('', page))).items():
            if count > 1:
                problems.append(f'{name}: id "{value}" used {count} times')
        for tag in IMG.findall(page):
            if not re.search(r'\salt\s*=', tag):
                problems.append(f'{name}: image without alt text {tag[:80]}')
        remote = re.findall(r'<script[^>]*\ssrc=["\'](https?:[^"\']+)', page, re.I)
        remote += re.findall(r'<link[^>]*rel=["\']stylesheet["\'][^>]*href=["\'](https?:[^"\']+)', page, re.I)
        remote += re.findall(r'(?:from|import)\s*\(?["\'](https?:[^"\']+)', page)
        remote += [url for block in re.findall(r'<script type="importmap">(.*?)</script>', page, re.S)
                   for url in re.findall(r'"(https?:[^"]+)"', block)]
        problems += [f'{name}: loads code from another site {url}' for url in remote]
    problems += [f'title used on {n} pages: {title}' for title, n in titles.items() if n > 1]
    return problems


def check_counts(output):
    """Counts written into the page have to match the catalogue they describe."""
    page = (output / 'index.html').read_text(encoding='utf-8')
    papers = json.loads((output / 'data' / 'catalog.json').read_text())['papers']
    groups = Counter(entry['group'] for entry in papers) | Counter(ALL=len(papers))
    shown = {html.unescape(group): int(count)
             for group, count in re.findall(r'data-group-filter="([^"]+)">[^<]*\((\d+)\)<', page)}
    return [] if shown == dict(groups) else [f'library filter counts {shown} do not match the catalogue {dict(groups)}']


def claim_script_warnings(output):
    """Verification scripts the ledger names that are not in the repository (reported, not fatal)."""
    claims = json.loads((output / 'data' / 'claims.json').read_text())['claims']
    return [f"{c['id']}: script not found at {c['script']}" for c in claims if not (ROOT / c['script']).exists()]


def check_llm_txt():
    """Verify llm.txt and llms.txt exist and match the canonical structured generator."""
    from generate_llm_txt import build_llm_text
    expected = build_llm_text()
    problems = []
    for rel in ('llm.txt', 'llms.txt', 'site/llm.txt', 'site/llms.txt'):
        path = ROOT / rel
        if not path.exists():
            problems.append(f'missing structured LLM file: {rel}')
        elif path.read_text(encoding='utf-8') != expected:
            problems.append(f'structured LLM file out of date (run scripts/generate_llm_txt.py): {rel}')
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'build/site')
    args = parser.parse_args()
    problems = check_vendor()
    manifest_problems, assets = check_manifest()
    problems += manifest_problems
    problems += check_llm_txt()
    copy_tree(args.output)
    add_head_tags(args.output)
    write_crawler_files(args.output)
    link_problems, external = check_links(args.output)
    problems += link_problems + check_pages(args.output) + check_counts(args.output)
    # The report is published, so it names no local path.
    report = dict(pages=len(html_pages(args.output)), assets=len(assets), external_links_not_fetched=external,
                  problems=problems, warnings=claim_script_warnings(args.output), passed=not problems)
    (args.output / 'build-report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
