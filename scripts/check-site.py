"""Check generated pages, search metadata and internal links before deployment."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
import xml.etree.ElementTree as ET

root = Path('public')
required = ['index.html', '404.html', 'sitemap.xml', 'robots.txt', 'index.xml', 'index.json',
            '_headers', 'assets/site.css', 'assets/site.js', 'tentang/index.html',
            'kontak/index.html', 'privasi/index.html', 'ketentuan/index.html', 'disclaimer/index.html', 'redaksi/index.html', 'riwayat/index.html', 'assets/theme.js']
for name in required:
    assert (root / name).is_file(), f'Missing output: {name}'
items = json.loads((root / 'index.json').read_text())
assert len(items) >= 100, f"Expected at least 100 guides, got {len(items)}"
assert len({x['url'] for x in items}) == len(items)
assert len({x['title'] for x in items}) == len(items)
for item in items:
    assert item['image'].startswith('/images/')
    assert (root / item['image'].lstrip('/')).is_file(), item['image']
    page = (root / item['url'].strip('/') / 'index.html').read_text(encoding='utf-8')
    assert 'Sumber foto' in page, item['url']
    if item['image'].endswith('.webp'):
        assert 'Rujukan' in page and 'Coba sekarang' in page, item['url']

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
        self.canonical = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')
        for key in ('href', 'src'):
            url = attrs.get(key, '')
            if url.startswith('/') and not url.startswith('//'):
                self.paths.append(unquote(urlsplit(url).path).lstrip('/'))

pages = list(root.rglob('*.html'))
canonicals = {}
for file in pages:
    text = file.read_text()
    assert '<html lang="id"' in text or '<html lang=id' in text, file
    assert '<title>' in text, file
    parser = Links()
    parser.feed(text)
    canonicals[file] = parser.canonical
    for path in parser.paths:
        destination = root / path
        assert destination.is_file() or (destination / 'index.html').is_file(), (file, path)
print(f'PASS: {len(pages)} HTML pages, {len(items)} guides; required output and internal links valid.')

base = canonicals[root / 'index.html']
assert base and base.startswith('https://') and base.endswith('/'), base
robots = set((root / 'robots.txt').read_text().splitlines())
assert 'User-agent: *' in robots
if base == 'https://peluangku.web.id/':
    assert 'Allow: /' in robots and 'Disallow: /' not in robots, robots
    assert f'Sitemap: {base}sitemap.xml' in robots, robots
else:
    assert 'Disallow: /' in robots and 'Allow: /' not in robots, robots

namespace = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
sitemap = ET.parse(root / 'sitemap.xml')
urls = [node.text for node in sitemap.findall('s:url/s:loc', namespace)]
assert urls and len(urls) == len(set(urls)), 'Empty sitemap or duplicate URLs'
assert all(url and url.startswith(base) for url in urls), 'Unexpected sitemap host'
for item in items:
    path = item['url'].strip('/')
    canonical = f'{base}{path}/'
    assert canonicals[root / path / 'index.html'] == canonical, canonical
    assert canonical in urls, f'Missing guide in sitemap: {canonical}'
print('PASS: guide canonicals, sitemap coverage and production/preview crawler directives.')
